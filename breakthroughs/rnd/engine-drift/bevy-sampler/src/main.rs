//! bevy-sampler — the engine leg of the P2-A engine-drift study (stage 1).
//!
//! Loads the Blender-exported glTF (PROTOCOL.md §3-§4), builds Bevy
//! `AnimationClip`s from its samplers/channels, and samples **Bevy's own
//! curve machinery** (`AnimationClip::sample_clamped`; rotations via
//! `AnimatableKeyframeCurve<Quat>` = slerp, translations via
//! `AnimatableKeyframeCurve<Vec3>` = lerp — bevy_animation 0.20.1) at pinned
//! fixed timesteps `t_f = f * frame_time` (f64, cast to f32 for Bevy).
//!
//! Writes the raw float joint stream (column-major per channel, frame-major
//! values) to JSON. Deterministic: no wall clock, no randomness, BTreeMap
//! ordering. Scale channels are skipped by declaration (constant ~1 in the
//! export; recorded in meta). Non-LINEAR interpolations are refused.
//!
//! Usage:
//!   bevy-sampler --in <clip.glb> --out <stream.json> --frames 640 --frame-time 0.008333

use std::collections::BTreeMap;
use std::fs;

use bevy_animation::animation_curves::{AnimatableCurve, AnimatableKeyframeCurve};
use bevy_animation::{animated_field, AnimationClip, AnimationTargetId};
use bevy_math::{Quat, Vec3};
use bevy_transform::components::Transform;
use gltf::Gltf;
use serde::Serialize;

struct ChannelData {
    key: String,
    node_path: String,
    prop: String,
    n_keys: usize,
    interpolation: String,
    times: Vec<f32>,
    target: AnimationTargetId,
    max_align_error: f64,
}

fn fail(msg: String) -> ! {
    eprintln!("bevy-sampler: ERROR: {}", msg);
    std::process::exit(1);
}

fn arg(args: &[String], name: &str) -> Option<String> {
    let mut it = args.iter();
    while let Some(a) = it.next() {
        if a == name {
            return it.next().cloned();
        }
    }
    None
}

/// Decode a FLOAT accessor of the GLB into flat f32s (packed layout only;
/// the exporter writes packed accessors — verified by the size check).
fn read_accessor_f32(gltf: &Gltf, acc: gltf::accessor::Accessor<'_>) -> Vec<f32> {
    use gltf::accessor::{DataType, Dimensions};
    if acc.data_type() != DataType::F32 {
        fail(format!("accessor component type is not FLOAT"));
    }
    let ncomp = match acc.dimensions() {
        Dimensions::Scalar => 1,
        Dimensions::Vec2 => 2,
        Dimensions::Vec3 => 3,
        Dimensions::Vec4 => 4,
        d => fail(format!("unsupported accessor dimensions {:?}", d)),
    };
    let count = acc.count();
    let offset = acc.offset();
    let view = match acc.view() {
        Some(v) => v,
        None => fail("accessor has no buffer view".into()),
    };
    let blob = match gltf.blob.as_deref() {
        Some(b) => b,
        None => fail("no binary payload (GLB expected)".into()),
    };
    let base = view.offset() + offset;
    let stride = view.stride().unwrap_or(ncomp * 4);
    let need = base + (count - 1) * stride + ncomp * 4;
    if need > blob.len() {
        fail(format!(
            "accessor read past end of GLB blob: need {} have {}",
            need,
            blob.len()
        ));
    }
    let mut out = Vec::with_capacity(count * ncomp);
    for i in 0..count {
        let row = base + i * stride;
        for c in 0..ncomp {
            let o = row + c * 4;
            let b = blob[o..o + 4].try_into().unwrap();
            out.push(f32::from_le_bytes(b));
        }
    }
    out
}

#[derive(Serialize)]
struct MetaChannel {
    key: String,
    node_path: String,
    prop: String,
    n_keys: usize,
    interpolation: String,
    max_key_align_error: f64,
}

#[derive(Serialize)]
struct Output {
    meta: BTreeMap<String, serde_json::Value>,
    data: BTreeMap<String, Vec<f64>>,
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let input = arg(&args, "--in").unwrap_or_else(|| fail("missing --in".into()));
    let output = arg(&args, "--out").unwrap_or_else(|| fail("missing --out".into()));
    let frames: u64 = arg(&args, "--frames")
        .unwrap_or_else(|| fail("missing --frames".into()))
        .parse()
        .unwrap_or_else(|_| fail("--frames not a number".into()));
    let frame_time: f64 = arg(&args, "--frame-time")
        .unwrap_or_else(|| fail("missing --frame-time".into()))
        .parse()
        .unwrap_or_else(|_| fail("--frame-time not a number".into()));

    let bytes = fs::read(&input).unwrap_or_else(|e| fail(format!("read {}: {}", input, e)));
    let gltf = Gltf::from_slice(&bytes).unwrap_or_else(|e| fail(format!("parse gltf: {}", e)));

    // ---- node paths: full path from each scene root ----
    let node_vec: Vec<_> = gltf.nodes().collect();
    let mut paths: BTreeMap<usize, String> = BTreeMap::new();
    for scene in gltf.scenes() {
        for root in scene.nodes() {
            let mut stack = vec![(root.index(), String::new())];
            while let Some((idx, prefix)) = stack.pop() {
                let name = node_vec[idx].name().unwrap_or("#unnamed").to_string();
                let path = if prefix.is_empty() { name.clone() } else { format!("{}/{}", prefix, name) };
                // overwrite is fine: paths are unique per node in this asset
                paths.insert(idx, path.clone());
                for c in node_vec[idx].children() {
                    stack.push((c.index(), path.clone()));
                }
            }
        }
    }

    // ---- build clips from animation channels ----
    let mut clip = AnimationClip::default();
    let mut channels: BTreeMap<String, ChannelData> = BTreeMap::new();
    let mut skipped_scale = 0usize;
    let mut duration: f32 = 0.0;

    for anim in gltf.animations() {
        for ch in anim.channels() {
            let target_obj = ch.target();
            let node_idx = target_obj.node().index();
            let sampler = ch.sampler();
            let interp = sampler.interpolation();
            let interp_name = match interp {
                gltf::animation::Interpolation::Linear => "Linear",
                gltf::animation::Interpolation::Step => "Step",
                gltf::animation::Interpolation::CubicSpline => "CubicSpline",
            };
            if interp_name != "Linear" {
                fail(format!("non-LINEAR interpolation {} — declared set is LINEAR only", interp_name));
            }
            let node_path = paths.get(&node_idx).cloned().unwrap_or_else(|| fail("channel node has no path".into()));
            let prop = match target_obj.property() {
                gltf::animation::Property::Translation => "translation",
                gltf::animation::Property::Rotation => "rotation",
                gltf::animation::Property::Scale => "scale",
                gltf::animation::Property::MorphTargetWeights => fail("morph weights channel".into()),
            };
            let times_f32 = read_accessor_f32(&gltf, sampler.input());
            let n_times = times_f32.len();
            let out_flat = read_accessor_f32(&gltf, sampler.output());
            let ncomp = out_flat.len() / n_times;

            if prop == "scale" {
                skipped_scale += 1;
                continue;
            }

            // strictly increasing times (AnimatableKeyframeCurve requires it)
            for w in times_f32.windows(2) {
                if !(w[0] < w[1]) {
                    fail(format!("channel {} times not strictly increasing", node_path));
                }
            }

            let target = AnimationTargetId::from_iter(node_path.split('/'));
            duration = duration.max(times_f32[n_times - 1]);

            match prop {
                "rotation" => {
                    assert_eq!(ncomp, 4);
                    let pairs: Vec<(f32, Quat)> = times_f32
                        .iter()
                        .zip(out_flat.chunks(4))
                        .map(|(t, v)| {
                            let q = Quat::from_xyzw(v[0], v[1], v[2], v[3]);
                            (*t, q)
                        })
                        .collect();
                    let curve = AnimatableKeyframeCurve::new(pairs.clone())
                        .unwrap_or_else(|e| fail(format!("rotation curve {}: {}", node_path, e)));
                    let ac = AnimatableCurve::new(animated_field!(Transform::rotation), curve);
                    clip.add_curve_to_target(target, ac);
                    channels.insert(format!("{}|rotation", node_path), ChannelData {
                        key: format!("{}|rotation", node_path),
                        node_path: node_path.clone(),
                        prop: "rotation".into(),
                        n_keys: n_times,
                        interpolation: interp_name.into(),
                        times: times_f32.clone(),
                        target,
                        max_align_error: 0.0,
                    });
                }
                "translation" => {
                    assert_eq!(ncomp, 3);
                    let pairs: Vec<(f32, Vec3)> = times_f32
                        .iter()
                        .zip(out_flat.chunks(3))
                        .map(|(t, v)| (*t, Vec3::new(v[0], v[1], v[2])))
                        .collect();
                    let curve = AnimatableKeyframeCurve::new(pairs.clone())
                        .unwrap_or_else(|e| fail(format!("translation curve {}: {}", node_path, e)));
                    let ac = AnimatableCurve::new(animated_field!(Transform::translation), curve);
                    clip.add_curve_to_target(target, ac);
                    channels.insert(format!("{}|translation", node_path), ChannelData {
                        key: format!("{}|translation", node_path),
                        node_path: node_path.clone(),
                        prop: "translation".into(),
                        n_keys: n_times,
                        interpolation: interp_name.into(),
                        times: times_f32.clone(),
                        target,
                        max_align_error: 0.0,
                    });
                }
                _ => unreachable!(),
            }
        }
    }

    if channels.is_empty() {
        fail("no animation channels found".into());
    }

    // ---- sample at pinned timesteps via Bevy's machinery ----
    let mut pinned_f64: Vec<f64> = Vec::with_capacity(frames as usize);
    let mut pinned_f32: Vec<f64> = Vec::with_capacity(frames as usize);
    for f in 0..frames {
        let t = f as f64 * frame_time;
        pinned_f64.push(t);
        pinned_f32.push(t as f32 as f64);
    }

    let mut data: BTreeMap<String, Vec<f64>> = BTreeMap::new();
    let mut meta_channels: Vec<MetaChannel> = Vec::new();

    for (key, ch) in channels.iter_mut() {
        let mut sampled: Vec<f64> = Vec::with_capacity(frames as usize * if ch.prop == "rotation" { 4 } else { 3 });
        let mut worst_align: f64 = 0.0;
        for f in 0..frames {
            let t = pinned_f32[f as usize] as f32;
            // nearest key time for the alignment diagnostic
            let mut nearest = f64::INFINITY;
            for kt in &ch.times {
                let d = (*kt as f64 - t as f64).abs();
                if d < nearest {
                    nearest = d;
                }
            }
            if nearest > worst_align {
                worst_align = nearest;
            }
            if ch.prop == "rotation" {
                let q = clip
                    .sample_clamped(animated_field!(Transform::rotation), ch.target, t)
                    .unwrap_or_else(|| fail(format!("no rotation curve for {}", ch.node_path)));
                sampled.extend_from_slice(&[q.x as f64, q.y as f64, q.z as f64, q.w as f64]);
            } else {
                let v = clip
                    .sample_clamped(animated_field!(Transform::translation), ch.target, t)
                    .unwrap_or_else(|| fail(format!("no translation curve for {}", ch.node_path)));
                sampled.extend_from_slice(&[v.x as f64, v.y as f64, v.z as f64]);
            }
        }
        ch.max_align_error = worst_align;
        data.insert(key.clone(), sampled);
    }

    for ch in channels.values() {
        meta_channels.push(MetaChannel {
            key: ch.key.clone(),
            node_path: ch.node_path.clone(),
            prop: ch.prop.clone(),
            n_keys: ch.n_keys,
            interpolation: ch.interpolation.clone(),
            max_key_align_error: ch.max_align_error,
        });
    }

    let mut meta: BTreeMap<String, serde_json::Value> = BTreeMap::new();
    meta.insert("source_glb".into(), serde_json::Value::String(input));
    meta.insert("frames".into(), serde_json::json!(frames));
    meta.insert("frame_time".into(), serde_json::json!(frame_time));
    meta.insert("pinned_times_f64".into(), serde_json::json!(pinned_f64));
    meta.insert("pinned_times_f32_as_f64".into(), serde_json::json!(pinned_f32));
    meta.insert("clip_duration".into(), serde_json::json!(duration as f64));
    meta.insert("channels".into(), serde_json::to_value(meta_channels).unwrap());
    meta.insert("skipped_scale_channels".into(), serde_json::json!(skipped_scale));
    meta.insert(
        "sampler".into(),
        serde_json::Value::String(
            "bevy_animation 0.20.1 AnimationClip::sample_clamped; rotation AnimatableKeyframeCurve<Quat> (slerp), translation AnimatableKeyframeCurve<Vec3> (lerp); times = f * frame_time (f64) cast to f32"
                .into(),
        ),
    );
    meta.insert(
        "bevy_versions".into(),
        serde_json::json!({
            "bevy_animation": "0.20.1",
            "bevy_math": "0.20.1",
            "bevy_transform": "0.20.1",
            "gltf": "1.4.1"
        }),
    );
    meta.insert(
        "determinism".into(),
        serde_json::Value::String("no wall clock, no randomness; BTreeMap ordering; two runs of the same input produce byte-identical output".into()),
    );

    let out = Output { meta, data };
    let text = serde_json::to_string(&out).unwrap_or_else(|e| fail(format!("serialize: {}", e)));
    fs::write(&output, text.as_bytes()).unwrap_or_else(|e| fail(format!("write {}: {}", output, e)));

    let mut align_worst: f64 = 0.0;
    for ch in channels.values() {
        align_worst = align_worst.max(ch.max_align_error);
    }
    println!(
        "bevy-sampler: wrote {} ({} channels, {} frames, clip duration {:.6}, worst key alignment {:.3e}, skipped {} scale channels)",
        output,
        channels.len(),
        frames,
        duration,
        align_worst,
        skipped_scale
    );
}
