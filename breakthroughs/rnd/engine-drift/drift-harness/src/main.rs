//! drift-harness — the reference leg + verdict machinery of the P2-A
//! engine-drift study (stage 1).
//!
//! Subcommands (PROTOCOL.md §6-§8; the order is enforced by run_all.sh and
//! by refusing to run without its frozen inputs):
//!
//!   measure       BVH (bvh-canon) + Bevy stream + calibration -> measurements.json
//!   declare-band  measurements.json -> band-declaration.json (frozen before verdicts)
//!   verdicts      frozen band -> all AgreementReport variants + adversarial + summary.json
//!
//! The reference stream: BVH file values (exact decimals -> f64 by the
//! declared rule) -> per-joint calibrated mapping (frozen constants from
//! scripts/calibrate.py) -> motion_replay_cert::quantize (Q16, outward
//! rounding) -> MotionProgram. The engine stream: the Bevy sampler's raw
//! f64 readings -> quantize -> MotionProgram. Both readers are labelled
//! Provenance::Real with the declared transform-space scope caveat.

use std::collections::BTreeMap;
use std::fs;
use std::time::{SystemTime, UNIX_EPOCH};

use bvh_canon::{Channel as BvhChannel, Decimal, Node, NodeKind};
use honest_core::{ClockId, Digest, Provenance, Sha256};
use motion_replay_cert::{
    compare_programs, quantize, AgreementReport, EventLog, Keyframe, LoggedEvent, MotionProgram,
    OffsetModel, QFormat, Reader, Stream,
};
use serde::{Deserialize, Serialize};

// ------------------------------------------------------------------ helpers

fn fail(msg: String) -> ! {
    eprintln!("drift-harness: ERROR: {}", msg);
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

fn sha256_hex(bytes: &[u8]) -> String {
    let mut h = Sha256::new();
    h.update(bytes);
    let d = h.finalize();
    const HEX: &[u8; 16] = b"0123456789abcdef";
    let mut s = String::with_capacity(64);
    for b in d.iter() {
        s.push(HEX[(b >> 4) as usize] as char);
        s.push(HEX[(b & 0xf) as usize] as char);
    }
    s
}

fn now_unix() -> u64 {
    SystemTime::now().duration_since(UNIX_EPOCH).map(|d| d.as_secs()).unwrap_or(0)
}

/// Declared decimal -> f64 rule (PROTOCOL.md §3): mantissa as f64 divided by
/// 10^(-exponent) as f64 for negative exponents (correctly-rounded IEEE
/// division); file decimals have <= 6 fraction digits, well inside exactness.
fn dec_to_f64(d: &Decimal) -> f64 {
    let m = d.mantissa();
    let e = d.exponent();
    let m_f = m as f64;
    if e >= 0 {
        if e > 22 {
            fail(format!("decimal exponent {} out of declared range", e));
        }
        m_f * 10f64.powi(e)
    } else {
        if -e > 22 {
            fail(format!("decimal exponent {} out of declared range", e));
        }
        m_f / 10f64.powi(-e)
    }
}

// ------------------------------------------------------------------ math
// Same formulas as scripts/calibrate.py (f64 IEEE; differences are far below
// the Q16 quantisation unit and cannot change any quantised value).

fn mat_mul(a: &[[f64; 3]; 3], b: &[[f64; 3]; 3]) -> [[f64; 3]; 3] {
    let mut out = [[0.0; 3]; 3];
    for i in 0..3 {
        for j in 0..3 {
            out[i][j] = a[i][0] * b[0][j] + a[i][1] * b[1][j] + a[i][2] * b[2][j];
        }
    }
    out
}

fn rot_axis(ax: usize, rad: f64) -> [[f64; 3]; 3] {
    let (c, s) = (rad.cos(), rad.sin());
    match ax {
        0 => [[1.0, 0.0, 0.0], [0.0, c, -s], [0.0, s, c]],
        1 => [[c, 0.0, s], [0.0, 1.0, 0.0], [-s, 0.0, c]],
        _ => [[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]],
    }
}

/// Shepperd's method, same branch order as calibrate.py.
fn mat_to_quat(r: &[[f64; 3]; 3]) -> [f64; 4] {
    let tr = r[0][0] + r[1][1] + r[2][2];
    let q = if tr > 0.0 {
        let s = (tr + 1.0).sqrt() * 2.0;
        [(r[2][1] - r[1][2]) / s, (r[0][2] - r[2][0]) / s, (r[1][0] - r[0][1]) / s, 0.25 * s]
    } else if r[0][0] > r[1][1] && r[0][0] > r[2][2] {
        let s = (1.0 + r[0][0] - r[1][1] - r[2][2]).sqrt() * 2.0;
        [0.25 * s, (r[0][1] + r[1][0]) / s, (r[0][2] + r[2][0]) / s, (r[2][1] - r[1][2]) / s]
    } else if r[1][1] > r[2][2] {
        let s = (1.0 + r[1][1] - r[0][0] - r[2][2]).sqrt() * 2.0;
        [(r[0][1] + r[1][0]) / s, 0.25 * s, (r[1][2] + r[2][1]) / s, (r[0][2] - r[2][0]) / s]
    } else {
        let s = (1.0 + r[2][2] - r[0][0] - r[1][1]).sqrt() * 2.0;
        [(r[0][2] + r[2][0]) / s, (r[1][2] + r[2][1]) / s, 0.25 * s, (r[1][0] - r[0][1]) / s]
    };
    let n = (q[0] * q[0] + q[1] * q[1] + q[2] * q[2] + q[3] * q[3]).sqrt();
    [q[0] / n, q[1] / n, q[2] / n, q[3] / n]
}

fn q_mul(a: &[f64; 4], b: &[f64; 4]) -> [f64; 4] {
    let (ax, ay, az, aw) = (a[0], a[1], a[2], a[3]);
    let (bx, by, bz, bw) = (b[0], b[1], b[2], b[3]);
    [
        aw * bx + ax * bw + ay * bz - az * by,
        aw * by - ax * bz + ay * bw + az * bx,
        aw * bz + ax * by - ay * bx + az * bw,
        aw * bw - ax * bx - ay * by - az * bz,
    ]
}

/// File joint rotation under a composition order ("xyz" means apply x first:
/// R = R_z * R_y * R_x for "zyx"-style strings; identical loop to
/// calibrate.py: R = ((I * R_first) * R_second) * R_third).
fn quat_composed(perm: &str, z: f64, x: f64, y: f64) -> [f64; 4] {
    let deg_to_rad = std::f64::consts::PI / 180.0;
    let ang = |axis: u8| -> f64 {
        match axis {
            b'x' => x * deg_to_rad,
            b'y' => y * deg_to_rad,
            _ => z * deg_to_rad,
        }
    };
    let mut r = [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]];
    for b in perm.bytes() {
        let axis = match b {
            b'x' => 0,
            b'y' => 1,
            _ => 2,
        };
        r = mat_mul(&r, &rot_axis(axis, ang(b)));
    }
    mat_to_quat(&r)
}

fn apply_g(qf: &[f64; 4], g: &[f64; 4], side: &str) -> [f64; 4] {
    match side {
        "left" => q_mul(g, qf),
        "right" => q_mul(qf, g),
        s => fail(format!("unknown G side {}", s)),
    }
}

// ------------------------------------------------------------------ calibration

#[derive(Deserialize)]
struct CalibJoint {
    perm: String,
    side: String,
    #[serde(rename = "G")]
    g: Vec<f64>,
    #[serde(rename = "spread", alias = "Spread")]
    _spread: f64,
    #[serde(rename = "n_winners", alias = "NWinners")]
    _n_winners: usize,
    #[serde(default)]
    motion_energy_deg_first_last: Vec<f64>,
}

#[derive(Deserialize)]
struct TransMapping {
    perm: Vec<usize>,
    signs: Vec<i32>,
    max_err: f64,
}

#[derive(Deserialize)]
struct Calib {
    status: String,
    #[serde(rename = "rotation_calibratable")]
    rotation: BTreeMap<String, CalibJoint>,
    #[serde(rename = "rotation_excluded")]
    excluded: BTreeMap<String, serde_json::Value>,
    #[serde(rename = "translation_mapping")]
    translation: Option<TransMapping>,
    #[serde(rename = "comparison_window_frames")]
    window_frames: u64,
}

// ------------------------------------------------------------------ BVH leg

struct JointInfo {
    name: String,
    chan_start: usize,
    channels: Vec<BvhChannel>,
    parent: Option<usize>,
}

struct BvhLeg {
    joints: Vec<JointInfo>,
    motion: Vec<Vec<f64>>,
    frame_time: f64,
    frames: usize,
    digest_hex: String,
}

fn walk_node(node: &Node, parent: Option<usize>, acc: &mut Vec<JointInfo>, flat: &mut usize) {
    let idx = acc.len();
    let name = node.name.clone().unwrap_or_else(|| fail("unnamed node".into()));
    acc.push(JointInfo {
        name,
        chan_start: *flat,
        channels: node.channels.clone(),
        parent,
    });
    *flat += node.channels.len();
    for (i, child) in node.children.iter().enumerate() {
        if child.kind == NodeKind::End {
            // end sites carry no channels and are excluded by declaration
            continue;
        }
        walk_node(child, Some(idx), acc, flat);
        let _ = i;
    }
}

fn load_bvh(path: &str) -> BvhLeg {
    let bytes = fs::read(path).unwrap_or_else(|e| fail(format!("read {}: {}", path, e)));
    let bvh = bvh_canon::parse(&bytes).unwrap_or_else(|e| fail(format!("bvh parse: {:?}", e)));
    let mut joints = Vec::new();
    let mut flat = 0usize;
    walk_node(&bvh.root, None, &mut joints, &mut flat);
    let motion: Vec<Vec<f64>> = bvh
        .motion
        .values
        .chunks(bvh.total_channels())
        .map(|row| row.iter().map(dec_to_f64).collect())
        .collect();
    BvhLeg {
        joints,
        motion,
        frame_time: dec_to_f64(&bvh.motion.frame_time),
        frames: bvh.motion.frames as usize,
        digest_hex: sha256_hex(&bytes),
    }
}

// ------------------------------------------------------------------ streams

#[derive(Clone)]
struct ChannelSpec {
    name: String,
    joint: String,
    /// "t0"/"t1"/"t2" or "r0".."r3"
    comp: String,
    kind: Kind,
}

#[derive(Clone, Copy, PartialEq)]
enum Kind {
    Translation,
    Rotation,
}

/// Build the declared channel list: root translations (t0..t2), then the
/// calibratable joints in BVH DFS order, each with r0..r3.
fn declared_channels(bvh: &BvhLeg, calib: &Calib) -> Vec<ChannelSpec> {
    let mut specs = Vec::new();
    // root translations first
    for c in 0..3 {
        specs.push(ChannelSpec {
            name: format!("root:t{}", c),
            joint: "root".to_string(),
            comp: format!("t{}", c),
            kind: Kind::Translation,
        });
    }
    // calibratable rotation joints in DFS order
    for j in &bvh.joints {
        if j.name == "root" {
            continue;
        }
        if calib.rotation.contains_key(&j.name) {
            for c in 0..4 {
                specs.push(ChannelSpec {
                    name: format!("{}:r{}", j.name, c),
                    joint: j.name.clone(),
                    comp: format!("r{}", c),
                    kind: Kind::Rotation,
                });
            }
        }
    }
    // root rotations last-but-one? NO — declared order: root:r0..r3 right
    // after root translations.
    let mut root_rots = Vec::new();
    if let Some(rj) = calib.rotation.get("root") {
        for c in 0..4 {
            root_rots.push(ChannelSpec {
                name: format!("root:r{}", c),
                joint: "root".to_string(),
                comp: format!("r{}", c),
                kind: Kind::Rotation,
            });
        }
        let _ = rj;
    }
    // insert root rotations after the root translations
    let mut out = Vec::new();
    for s in specs {
        let is_root_t2 = s.name == "root:t2";
        out.push(s);
        if is_root_t2 {
            out.extend(root_rots.iter().cloned());
        }
    }
    out
}

fn joint_angles_at(bvh: &BvhLeg, j: &JointInfo, frame: usize) -> (f64, f64, f64) {
    let row = &bvh.motion[frame];
    let mut zx: Option<f64> = None;
    let mut xx: Option<f64> = None;
    let mut yx: Option<f64> = None;
    for (k, ch) in j.channels.iter().enumerate() {
        match ch {
            BvhChannel::Zrotation => zx = Some(row[j.chan_start + k]),
            BvhChannel::Xrotation => xx = Some(row[j.chan_start + k]),
            BvhChannel::Yrotation => yx = Some(row[j.chan_start + k]),
            _ => {}
        }
    }
    (zx.unwrap_or(0.0), xx.unwrap_or(0.0), yx.unwrap_or(0.0))
}

/// Reference f64 stream: [channel][frame] values.
fn reference_streams(bvh: &BvhLeg, calib: &Calib, specs: &[ChannelSpec], frames: u64) -> Vec<Vec<f64>> {
    let jidx: BTreeMap<String, usize> = bvh.joints.iter().enumerate().map(|(i, j)| (j.name.clone(), i)).collect();
    let trans = calib.translation.as_ref().expect("translation mapping missing");
    let mut out: Vec<Vec<f64>> = vec![Vec::with_capacity(frames as usize); specs.len()];
    for f in 0..frames as usize {
        for (si, spec) in specs.iter().enumerate() {
            let v = match spec.kind {
                Kind::Translation => {
                    let j = &bvh.joints[jidx[&spec.joint]];
                    let row = &bvh.motion[f];
                    // position channels of the joint, in declaration order
                    let pos: Vec<usize> = j
                        .channels
                        .iter()
                        .enumerate()
                        .filter(|(_, c)| matches!(c, BvhChannel::Xposition | BvhChannel::Yposition | BvhChannel::Zposition))
                        .map(|(k, _)| k)
                        .collect();
                    let comp: usize = spec.comp[1..].parse().unwrap();
                    let fp = row[j.chan_start + pos[trans.perm[comp]]];
                    trans.signs[comp] as f64 * fp
                }
                Kind::Rotation => {
                    let j = &bvh.joints[jidx[&spec.joint]];
                    let (z, x, y) = joint_angles_at(bvh, j, f);
                    let cj = &calib.rotation[&spec.joint];
                    let qf = quat_composed(&cj.perm, z, x, y);
                    let g = [cj.g[0], cj.g[1], cj.g[2], cj.g[3]];
                    let q = apply_g(&qf, &g, &cj.side);
                    let comp: usize = spec.comp[1..].parse().unwrap();
                    q[comp]
                }
            };
            out[si].push(v);
        }
    }
    out
}

/// Bevy f64 stream from the sampler JSON: [channel][frame].
fn bevy_streams(path: &str, specs: &[ChannelSpec]) -> Vec<Vec<f64>> {
    let text = fs::read_to_string(path).unwrap_or_else(|e| fail(format!("read {}: {}", path, e)));
    let v: serde_json::Value = serde_json::from_str(&text).unwrap_or_else(|e| fail(format!("parse stream: {}", e)));
    let data = v["data"].as_object().expect("stream data missing");
    // map node last-segment -> channel key
    let mut node_keys: BTreeMap<String, String> = BTreeMap::new();
    for key in data.keys() {
        let (node_path, prop) = key.rsplit_once('|').unwrap_or_else(|| fail(format!("bad key {}", key)));
        let last = node_path.rsplit('/').next().unwrap_or(node_path).to_string();
        let entry = format!("{}|{}", last, prop);
        if node_keys.insert(entry.clone(), key.clone()).is_some() {
            fail(format!("duplicate node channel {}", entry));
        }
    }
    let mut out: Vec<Vec<f64>> = vec![Vec::new(); specs.len()];
    for (si, spec) in specs.iter().enumerate() {
        let prop = match spec.kind {
            Kind::Translation => "translation",
            Kind::Rotation => "rotation",
        };
        let key = node_keys
            .get(&format!("{}|{}", spec.joint, prop))
            .cloned()
            .unwrap_or_else(|| fail(format!("no bevy channel for {}:{}", spec.joint, prop)));
        let vals = data.get(key.as_str()).and_then(|v| v.as_array()).expect("channel array");
        let ncomp = match spec.kind {
            Kind::Translation => 3,
            Kind::Rotation => 4,
        };
        let comp: usize = spec.comp[1..].parse().unwrap();
        let mut col = Vec::with_capacity(vals.len() / ncomp);
        for frame in 0..vals.len() / ncomp {
            col.push(vals[frame * ncomp + comp].as_f64().expect("f64 value"));
        }
        out[si] = col;
    }
    out
}

// ------------------------------------------------------------------ programs

fn quantize_col(values: &[f64], q: &QFormat) -> (Vec<i64>, usize) {
    let mut ints = Vec::with_capacity(values.len());
    let mut w0 = 0usize;
    for v in values {
        let r = quantize(*v, q).unwrap_or_else(|e| fail(format!("quantize: {:?}", e)));
        if r.width() == 0 {
            w0 += 1;
        }
        ints.push(r.q);
    }
    (ints, w0)
}

fn build_program(refs: &[Vec<f64>], bevy: &[Vec<f64>], specs: &[ChannelSpec], frames: u64) -> (MotionProgram, MotionProgram, Stats) {
    let q = QFormat::q16();
    let mut streams = Vec::with_capacity(specs.len());
    for (i, _) in specs.iter().enumerate() {
        streams.push(Stream { channel: i as i32, q });
    }
    let mut ref_keys = Vec::with_capacity(specs.len() * frames as usize);
    let mut bevy_keys = Vec::with_capacity(specs.len() * frames as usize);
    let (mut rw0, mut rw1, mut bw0, mut bw1) = (0usize, 0usize, 0usize, 0usize);
    for f in 0..frames {
        for (si, _) in specs.iter().enumerate() {
            let (ri, w0r) = quantize_col(&refs[si][f as usize..f as usize + 1], &q);
            ref_keys.push(Keyframe { frame: f, channel: si as i32, value: ri[0] });
            rw0 += w0r;
            rw1 += 1 - w0r;
            let (bi, w0b) = quantize_col(&bevy[si][f as usize..f as usize + 1], &q);
            bevy_keys.push(Keyframe { frame: f, channel: si as i32, value: bi[0] });
            bw0 += w0b;
            bw1 += 1 - w0b;
        }
    }
    let prog_ref = MotionProgram { frame_count: frames, streams: streams.clone(), keys: ref_keys };
    let prog_bevy = MotionProgram { frame_count: frames, streams, keys: bevy_keys };
    prog_ref.validate().unwrap_or_else(|e| fail(format!("ref program invalid: {:?}", e)));
    prog_bevy.validate().unwrap_or_else(|e| fail(format!("bevy program invalid: {:?}", e)));
    let stats = Stats { ref_width0: rw0, ref_width1: rw1, bevy_width0: bw0, bevy_width1: bw1 };
    (prog_ref, prog_bevy, stats)
}

struct Stats {
    ref_width0: usize,
    ref_width1: usize,
    bevy_width0: usize,
    bevy_width1: usize,
}

fn event_log(clock: ClockId, source: &str, frames: u64) -> EventLog {
    EventLog {
        clock,
        source: source.to_string(),
        provenance: Provenance::Real,
        events: (0..frames).map(|f| LoggedEvent { event: f as u32, frame: f as i64 }).collect(),
    }
}

fn make_readers(
    prog_ref: &MotionProgram,
    prog_bevy: &MotionProgram,
    frames: u64,
    bvh_digest: &str,
    glb_digest: &str,
    stream_digest: &str,
) -> Vec<Reader> {
    vec![
        Reader {
            name: "reference-bvh-canon-0.1.0".to_string(),
            program: prog_ref.clone(),
            log: event_log(ClockId(1), &format!("bvh-canon/accad_swagger.bvh sha256:{}", bvh_digest), frames),
        },
        Reader {
            name: "bevy-headless-0.20.1".to_string(),
            program: prog_bevy.clone(),
            log: event_log(ClockId(2), &format!("bevy-sampler/clip.glb sha256:{} stream-sha256:{} frames={}", glb_digest, stream_digest, frames), frames),
        },
    ]
}

// ------------------------------------------------------------------ measure

#[derive(Serialize)]
struct PerChannel {
    name: String,
    max_abs_dev_q16: i128,
    motion_energy_bevy: f64,
    motion_energy_ref: f64,
}

#[derive(Serialize)]
struct Measurements {
    schema: String,
    generated_unix: u64,
    inputs: BTreeMap<String, String>,
    frame_count: u64,
    channel_count: usize,
    channels: Vec<PerChannel>,
    max_abs_deviation_q16: i128,
    first_divergent_window: Option<u64>,
    first_divergent_frame: Option<u64>,
    compared_windows: u64,
    per_window_max_q16: Vec<i128>,
    quantization_widths: BTreeMap<String, serde_json::Value>,
    calibration: BTreeMap<String, serde_json::Value>,
    provenance: BTreeMap<String, String>,
    no_verdict_fields: String,
}

fn cmd_measure(args: &[String]) {
    let bvh_path = arg(args, "--bvh").unwrap_or_else(|| fail("missing --bvh".into()));
    let stream_path = arg(args, "--bevy-stream").unwrap_or_else(|| fail("missing --bevy-stream".into()));
    let calib_path = arg(args, "--calibration").unwrap_or_else(|| fail("missing --calibration".into()));
    let glb_path = arg(args, "--glb").unwrap_or_else(|| fail("missing --glb".into()));
    let out_path = arg(args, "--out").unwrap_or_else(|| fail("missing --out".into()));
    let frames: u64 = arg(args, "--frames").unwrap_or_else(|| fail("missing --frames".into())).parse().unwrap();

    let calib_text = fs::read_to_string(&calib_path).unwrap_or_else(|e| fail(format!("read {}: {}", calib_path, e)));
    let calib: Calib = serde_json::from_str(&calib_text).unwrap_or_else(|e| fail(format!("parse calibration: {}", e)));
    if calib.status != "CALIBRATED" {
        fail(format!("calibration status is {} — refusing", calib.status));
    }

    let bvh = load_bvh(&bvh_path);
    let specs = declared_channels(&bvh, &calib);
    let refs = reference_streams(&bvh, &calib, &specs, frames);
    let bevy = bevy_streams(&stream_path, &specs);

    // frame-count sanity
    for (si, spec) in specs.iter().enumerate() {
        if refs[si].len() != frames as usize {
            fail(format!("ref channel {} length {} != {}", spec.name, refs[si].len(), frames));
        }
        if bevy[si].len() != frames as usize {
            fail(format!("bevy channel {} length {} != {}", spec.name, bevy[si].len(), frames));
        }
    }

    let (prog_ref, prog_bevy, stats) = build_program(&refs, &bevy, &specs, frames);

    let comp = compare_programs(&prog_ref, &prog_bevy, 16).unwrap_or_else(|e| fail(format!("compare: {:?}", e)));

    // per-channel deviations + motion energies
    let mut channels = Vec::new();
    let mut per_window: Vec<i128> = vec![0; (frames / 16 + if frames % 16 != 0 { 1 } else { 0 }) as usize];
    // resolved-value based per-channel stats
    let ra = motion_replay_cert::Resolved::new(&prog_ref).unwrap();
    let rb = motion_replay_cert::Resolved::new(&prog_bevy).unwrap();
    for (si, spec) in specs.iter().enumerate() {
        let va = &ra.values[si];
        let vb = &rb.values[si];
        let mut maxd: i128 = 0;
        for f in 0..frames as usize {
            let d = (va[f] as i128 - vb[f] as i128).abs();
            if d > maxd {
                maxd = d;
            }
            let w = (f / 16) as usize;
            if w < per_window.len() && d > per_window[w] {
                per_window[w] = d;
            }
        }
        // motion energy: max - min of the f64 streams
        let me_b = bevy[si].iter().cloned().fold(f64::MIN, f64::max) - bevy[si].iter().cloned().fold(f64::MAX, f64::min);
        let me_r = refs[si].iter().cloned().fold(f64::MIN, f64::max) - refs[si].iter().cloned().fold(f64::MAX, f64::min);
        channels.push(PerChannel {
            name: spec.name.clone(),
            max_abs_dev_q16: maxd,
            motion_energy_bevy: me_b,
            motion_energy_ref: me_r,
        });
    }

    let glb_bytes = fs::read(&glb_path).unwrap_or_else(|e| fail(format!("read {}: {}", glb_path, e)));
    let stream_bytes = fs::read(&stream_path).unwrap_or_else(|e| fail(format!("read {}: {}", stream_path, e)));
    let calib_bytes = fs::read(&calib_path).unwrap_or_else(|e| fail(format!("read {}: {}", calib_path, e)));
    let bvh_bytes = fs::read(&bvh_path).unwrap_or_else(|e| fail(format!("read {}: {}", bvh_path, e)));

    let mut inputs = BTreeMap::new();
    inputs.insert("bvh_sha256".to_string(), sha256_hex(&bvh_bytes));
    inputs.insert("glb_sha256".to_string(), sha256_hex(&glb_bytes));
    inputs.insert("bevy_stream_sha256".to_string(), sha256_hex(&stream_bytes));
    inputs.insert("calibration_sha256".to_string(), sha256_hex(&calib_bytes));

    let mut calibration_summary = BTreeMap::new();
    calibration_summary.insert("status".to_string(), serde_json::json!(calib.status));
    calibration_summary.insert("calibratable_joints".to_string(), serde_json::json!(calib.rotation.keys().cloned().collect::<Vec<_>>()));
    calibration_summary.insert("excluded_joints".to_string(), serde_json::json!(calib.excluded.keys().cloned().collect::<Vec<_>>()));
    calibration_summary.insert("excluded_best_spreads".to_string(), serde_json::to_value(&calib.excluded).unwrap());
    calibration_summary.insert("translation_mapping".to_string(), serde_json::json!({
        "perm": calib.translation.as_ref().map(|t| &t.perm),
        "signs": calib.translation.as_ref().map(|t| &t.signs),
        "max_err": calib.translation.as_ref().map(|t| t.max_err),
    }));

    let mut widths = BTreeMap::new();
    widths.insert("reference_width0".to_string(), serde_json::json!(stats.ref_width0));
    widths.insert("reference_width1".to_string(), serde_json::json!(stats.ref_width1));
    widths.insert("bevy_width0".to_string(), serde_json::json!(stats.bevy_width0));
    widths.insert("bevy_width1".to_string(), serde_json::json!(stats.bevy_width1));

    let mut provenance = BTreeMap::new();
    provenance.insert("reference".to_string(), "REAL (bvh-canon 0.1.0 reading of the fetched ACCAD file; exact decimals -> f64 by the declared rule)".to_string());
    provenance.insert("engine".to_string(), "REAL (bevy_animation 0.20.1 AnimationClip::sample_clamped at pinned times over the Blender-exported glTF)".to_string());
    provenance.insert("scope_caveat".to_string(), "agreement is over joint transform values, not rendered images (L3 §5 limitation applies)".to_string());

    let m = Measurements {
        schema: "engine-drift/measurements/v0".to_string(),
        generated_unix: now_unix(),
        inputs,
        frame_count: frames,
        channel_count: specs.len(),
        channels,
        max_abs_deviation_q16: comp.max_abs_deviation,
        first_divergent_window: comp.divergence.first,
        first_divergent_frame: comp.first_divergent_frame,
        compared_windows: comp.divergence.compared,
        per_window_max_q16: per_window,
        quantization_widths: widths,
        calibration: calibration_summary,
        provenance,
        no_verdict_fields: "this file carries NO verdict; verdicts live in verdict-*.json".to_string(),
    };
    let text = serde_json::to_string_pretty(&m).unwrap();
    fs::write(&out_path, text.as_bytes()).unwrap_or_else(|e| fail(format!("write {}: {}", out_path, e)));
    println!("drift-harness measure: wrote {} (channels={}, max_abs_dev={} Q16 units, first_divergent_frame={:?})",
        out_path, specs.len(), comp.max_abs_deviation, comp.first_divergent_frame);
}

// ------------------------------------------------------------------ declare-band

#[derive(Serialize)]
struct BandDecl {
    schema: String,
    generated_unix: u64,
    b_design: i64,
    b_decl: i64,
    ladder: Vec<i64>,
    max_abs_deviation_q16: i128,
    measurements_sha256: String,
    frozen_before_verdict: bool,
    rule: String,
}

fn cmd_declare_band(args: &[String]) {
    let meas_path = arg(args, "--measurements").unwrap_or_else(|| fail("missing --measurements".into()));
    let out_path = arg(args, "--out").unwrap_or_else(|| fail("missing --out".into()));
    let text = fs::read_to_string(&meas_path).unwrap_or_else(|e| fail(format!("read {}: {}", meas_path, e)));
    let v: serde_json::Value = serde_json::from_str(&text).unwrap_or_else(|e| fail(format!("parse: {}", e)));
    let max_abs = v["max_abs_deviation_q16"].as_i64().expect("max_abs");
    let bytes = fs::read(&meas_path).unwrap();
    let ladder: Vec<i64> = (0..13).map(|i| 1i64 << i).collect();
    let b_decl = ladder.iter().copied().find(|b| *b >= max_abs as i64)
        .unwrap_or_else(|| fail(format!("max_abs {} exceeds ladder", max_abs)));
    // B_design = 16 is frozen in PROTOCOL.md §6 before any measurement.
    let d = BandDecl {
        schema: "engine-drift/band-declaration/v0".to_string(),
        generated_unix: now_unix(),
        b_design: 16,
        b_decl,
        ladder,
        max_abs_deviation_q16: max_abs as i128,
        measurements_sha256: sha256_hex(&bytes),
        frozen_before_verdict: true,
        rule: "PROTOCOL.md §6: B_decl = smallest ladder value >= measured max_abs_deviation, frozen before any verdict runs; never re-fit after.".to_string(),
    };
    let text = serde_json::to_string_pretty(&d).unwrap();
    fs::write(&out_path, text.as_bytes()).unwrap_or_else(|e| fail(format!("write {}: {}", out_path, e)));
    println!("drift-harness declare-band: B_design=16, B_decl={} (max_abs={} Q16) -> {}", b_decl, max_abs, out_path);
}

// ------------------------------------------------------------------ verdicts

#[derive(Serialize, Deserialize)]
struct BandDeclFile {
    b_design: i64,
    b_decl: i64,
    max_abs_deviation_q16: i128,
    measurements_sha256: String,
    frozen_before_verdict: bool,
}

struct VerdictRow {
    file: String,
    verdict: String,
    claim: String,
    band: Option<i64>,
    max_abs: i128,
    first_divergent_frame: Option<u64>,
    offsets: String,
    reverify: String,
}

fn cmd_verdicts(args: &[String]) {
    let bvh_path = arg(args, "--bvh").unwrap_or_else(|| fail("missing --bvh".into()));
    let stream_path = arg(args, "--bevy-stream").unwrap_or_else(|| fail("missing --bevy-stream".into()));
    let calib_path = arg(args, "--calibration").unwrap_or_else(|| fail("missing --calibration".into()));
    let glb_path = arg(args, "--glb").unwrap_or_else(|| fail("missing --glb".into()));
    let band_path = arg(args, "--band-decl").unwrap_or_else(|| fail("missing --band-decl".into()));
    let out_dir = arg(args, "--out-dir").unwrap_or_else(|| fail("missing --out-dir".into()));
    let frames: u64 = arg(args, "--frames").unwrap_or_else(|| fail("missing --frames".into())).parse().unwrap();
    let stream_run_b = arg(args, "--stream-run-b");

    let band_text = fs::read_to_string(&band_path).unwrap_or_else(|e| fail(format!("read {}: {}", band_path, e)));
    let band: BandDeclFile = serde_json::from_str(&band_text).unwrap_or_else(|e| fail(format!("parse band decl: {}", e)));
    if !band.frozen_before_verdict {
        fail("band declaration not frozen".into());
    }

    let calib_text = fs::read_to_string(&calib_path).unwrap_or_else(|e| fail(format!("read {}: {}", calib_path, e)));
    let calib: Calib = serde_json::from_str(&calib_text).unwrap_or_else(|e| fail(format!("parse calibration: {}", e)));
    if calib.status != "CALIBRATED" {
        fail(format!("calibration status is {} — refusing", calib.status));
    }

    let bvh = load_bvh(&bvh_path);
    let specs = declared_channels(&bvh, &calib);
    let refs = reference_streams(&bvh, &calib, &specs, frames);
    let bevy = bevy_streams(&stream_path, &specs);
    let (prog_ref, prog_bevy, _stats) = build_program(&refs, &bevy, &specs, frames);

    let glb_bytes = fs::read(&glb_path).unwrap_or_else(|e| fail(format!("read glb: {}", e)));
    let stream_bytes = fs::read(&stream_path).unwrap_or_else(|e| fail(format!("read stream: {}", e)));
    let readers = make_readers(&prog_ref, &prog_bevy, frames, &bvh.digest_hex, &sha256_hex(&glb_bytes), &sha256_hex(&stream_bytes));

    let mut rows: Vec<VerdictRow> = Vec::new();

    let issue_variant = |name: &str, band: Option<i64>, h: i64, readers: &Vec<Reader>, decl_lo: i64, decl_hi: i64| -> VerdictRow {
        let model = OffsetModel::new(decl_lo, decl_hi, h, 1).expect("model");
        let report = AgreementReport::issue(readers, &model, 16, band)
            .unwrap_or_else(|e| fail(format!("{}: issue: {:?}", name, e)));
        let reverify = report.reverify().unwrap_or_else(|e| fail(format!("{}: reverify: {:?}", name, e)));
        let offsets: Vec<String> = report.offsets.iter().map(|o| format!("clock{}:[{},{}]{}", o.clock.0, o.lo, o.hi, if o.full { "" } else { "" })).collect();
        let json_text = report.to_json().unwrap_or_else(|e| fail(format!("{}: json: {:?}", name, e)));
        let path = format!("{}/{}.json", out_dir, name);
        fs::write(&path, json_text.as_bytes()).unwrap_or_else(|e| fail(format!("write {}: {}", path, e)));
        VerdictRow {
            file: path,
            verdict: report.verdict.code().to_string(),
            claim: report.claim.code().to_string(),
            band,
            max_abs: report.max_abs_deviation,
            first_divergent_frame: report.first_divergent_frame,
            offsets: offsets.join(" "),
            reverify: reverify.code().to_string(),
        }
    };

    rows.push(issue_variant("verdict-primary", Some(band.b_decl), 1, &readers, -1, 1));
    rows.push(issue_variant("verdict-design-band", Some(band.b_design), 1, &readers, -1, 1));
    rows.push(issue_variant("verdict-unbounded", None, 1, &readers, -1, 1));
    for h in 1..=4 {
        rows.push(issue_variant(&format!("verdict-offsets-h{}", h), Some(band.b_decl), h, &readers, -1, 1));
    }
    // Supplementary D4 control: a WIDER declared offset range, so the
    // observation-half-width widening is observable (the primary model's
    // declared [-1,1] range dominates and caps the set — measured fact,
    // recorded in summary). The primary verdict's model stays frozen.
    for h in 1..=4 {
        rows.push(issue_variant(&format!("verdict-offsets-wide-h{}", h), Some(band.b_decl), h, &readers, -8, 8));
    }

    // ---- adversarial: +10 deg local-Z injection into the Bevy reader's head
    // joint from frame 320 onward (PROTOCOL.md §8 D3).
    let inj_joint = "head";
    let mut adv_bevy = bevy.clone();
    if !specs.iter().any(|s| s.joint == inj_joint && s.kind == Kind::Rotation) {
        fail(format!("adversarial joint {} has no rotation streams", inj_joint));
    }
    // rotate the whole quaternion: q' = q * quat(10 deg about local Z)
    let half = 5.0f64.to_radians();
    let qz = [0.0f64, 0.0f64, half.sin(), half.cos()];
    // recompute the four head components per frame from the injected quaternion
    let head_specs: Vec<usize> = specs.iter().enumerate()
        .filter(|(_, s)| s.joint == inj_joint && s.kind == Kind::Rotation)
        .map(|(i, _)| i)
        .collect();
    for f in 320..frames {
        let fi = f as usize;
        let q = [
            adv_bevy[head_specs[0]][fi],
            adv_bevy[head_specs[1]][fi],
            adv_bevy[head_specs[2]][fi],
            adv_bevy[head_specs[3]][fi],
        ];
        let q2 = q_mul(&q, &qz);
        for (c, si) in head_specs.iter().enumerate() {
            adv_bevy[*si][fi] = q2[c];
        }
    }
    let (_prog_ref2, prog_bevy_adv, _s2) = build_program(&refs, &adv_bevy, &specs, frames);
    let adv_readers = make_readers(&prog_ref, &prog_bevy_adv, frames, &bvh.digest_hex, &sha256_hex(&glb_bytes), &sha256_hex(&stream_bytes));
    rows.push(issue_variant("adversarial-verdict", Some(band.b_decl), 1, &adv_readers, -1, 1));

    // ---- adversarial localization diagnostic: per-window max deviations;
    // the first window exceeding B_decl localises the injection (baseline
    // f32 noise stays below B_decl by construction of the band).
    let ra_adv = motion_replay_cert::Resolved::new(&prog_ref).unwrap();
    let rb_adv = motion_replay_cert::Resolved::new(&prog_bevy_adv).unwrap();
    let n_windows = (frames / 16 + if frames % 16 != 0 { 1 } else { 0 }) as usize;
    let mut adv_window_max = vec![0i128; n_windows];
    for si in 0..specs.len() {
        for f in 0..frames as usize {
            let d = (ra_adv.values[si][f] as i128 - rb_adv.values[si][f] as i128).abs();
            let w = f / 16;
            if (w as usize) < n_windows && d > adv_window_max[w as usize] {
                adv_window_max[w as usize] = d;
            }
        }
    }
    let first_adv_window = adv_window_max.iter().position(|m| *m > band.b_decl as i128);
    let adv_loc = serde_json::json!({
        "schema": "engine-drift/adversarial-localization/v0",
        "injection": "10 deg local-Z on head, q' = q*quat(10deg), from frame 320, bevy reader",
        "rule": "first window (16 frames) whose max deviation exceeds B_decl",
        "b_decl": band.b_decl,
        "first_window_above_b_decl": first_adv_window,
        "first_frame_above_b_decl": first_adv_window.map(|w| (w as u64) * 16),
        "per_window_max_q16": adv_window_max,
    });
    fs::write(format!("{}/adversarial-localization.json", out_dir), serde_json::to_string_pretty(&adv_loc).unwrap().as_bytes())
        .unwrap_or_else(|e| fail(format!("write adversarial-localization: {}", e)));

    // ---- D1: determinism of the sampler across two runs ----
    let mut d1 = serde_json::Map::new();
    match stream_run_b {
        Some(b) => {
            let a_bytes = fs::read(&stream_path).unwrap();
            let b_bytes = fs::read(&b).unwrap_or_else(|e| fail(format!("read {}: {}", b, e)));
            let ha = sha256_hex(&a_bytes);
            let hb = sha256_hex(&b_bytes);
            d1.insert("run_a_sha256".to_string(), serde_json::json!(ha));
            d1.insert("run_b_sha256".to_string(), serde_json::json!(hb));
            d1.insert("identical".to_string(), serde_json::json!(ha == hb));
        }
        None => {
            d1.insert("note".to_string(), serde_json::json!("no --stream-run-b given"));
        }
    }

    // ---- D4: offset-set widening check ----
    let d4: Vec<serde_json::Value> = rows.iter()
        .filter(|r| r.file.contains("offsets-h"))
        .map(|r| serde_json::json!({ "file": r.file, "offsets": r.offsets }))
        .collect();

    let summary = serde_json::json!({
        "schema": "engine-drift/summary/v0",
        "generated_unix": now_unix(),
        "verdicts": rows.iter().map(|r| serde_json::json!({
            "file": r.file,
            "verdict": r.verdict,
            "claim": r.claim,
            "band": r.band,
            "max_abs_deviation_q16": r.max_abs,
            "first_divergent_frame": r.first_divergent_frame,
            "offsets": r.offsets,
            "reverify_verdict": r.reverify,
        })).collect::<Vec<_>>(),
        "d1_determinism": serde_json::Value::Object(d1),
        "d4_offset_widening": d4,
        "d4_note": "the primary model's declared range [-1,1] dominates for all h in {1..4} (set capped at [-1,1]); the wide sweep (declared [-8,8]) is the supplementary control demonstrating actor-clocks widening on REAL logs",
        "adversarial_localization_file": "adversarial-localization.json",
        "adversarial_injection": {
            "joint": inj_joint,
            "rotation": "10 deg about local Z, q' = q * quat(10deg)",
            "from_frame": 320,
            "reader": "bevy-headless-0.20.1",
        },
        "band": { "b_design": band.b_design, "b_decl": band.b_decl, "max_abs_deviation_q16": band.max_abs_deviation_q16 },
        "provenance": { "reference": "REAL", "engine": "REAL", "note": "first REAL cross-stream run of motion-replay-cert 0.1.0 against real engine output" },
    });
    let summary_path = format!("{}/summary.json", out_dir);
    fs::write(&summary_path, serde_json::to_string_pretty(&summary).unwrap().as_bytes())
        .unwrap_or_else(|e| fail(format!("write {}: {}", summary_path, e)));

    println!("drift-harness verdicts: wrote {} verdict files + {}", out_dir, summary_path);
    for r in &rows {
        println!("  {:32} verdict={:24} claim={:16} band={:?} max_abs={} first_div_frame={:?} reverify={}",
            r.file.rsplit('/').next().unwrap(), r.verdict, r.claim, r.band, r.max_abs, r.first_divergent_frame, r.reverify);
        println!("      offsets: {}", r.offsets);
    }
}

// ------------------------------------------------------------------ fingerprints

/// Emit both readers' per-window increment fingerprints (window 16) and their
/// divergence, so the fingerprint artifacts travel as JSON (task requirement).
fn cmd_fingerprints(args: &[String]) {
    let bvh_path = arg(args, "--bvh").unwrap_or_else(|| fail("missing --bvh".into()));
    let stream_path = arg(args, "--bevy-stream").unwrap_or_else(|| fail("missing --bevy-stream".into()));
    let calib_path = arg(args, "--calibration").unwrap_or_else(|| fail("missing --calibration".into()));
    let out_path = arg(args, "--out").unwrap_or_else(|| fail("missing --out".into()));
    let frames: u64 = arg(args, "--frames").unwrap_or_else(|| fail("missing --frames".into())).parse().unwrap();

    let calib_text = fs::read_to_string(&calib_path).unwrap_or_else(|e| fail(format!("read {}: {}", calib_path, e)));
    let calib: Calib = serde_json::from_str(&calib_text).unwrap_or_else(|e| fail(format!("parse calibration: {}", e)));
    if calib.status != "CALIBRATED" {
        fail(format!("calibration status is {} — refusing", calib.status));
    }
    let bvh = load_bvh(&bvh_path);
    let specs = declared_channels(&bvh, &calib);
    let refs = reference_streams(&bvh, &calib, &specs, frames);
    let bevy = bevy_streams(&stream_path, &specs);
    let (prog_ref, prog_bevy, _stats) = build_program(&refs, &bevy, &specs, frames);

    let ra = motion_replay_cert::Resolved::new(&prog_ref).unwrap();
    let rb = motion_replay_cert::Resolved::new(&prog_bevy).unwrap();
    let wa = ra.windows(16).unwrap();
    let wb = rb.windows(16).unwrap();
    let div = motion_replay_cert::first_divergence(&wa, &wb);

    let ref_map = fingerprints_hexmap(&wa);
    let bevy_map = fingerprints_hexmap(&wb);

    let doc = serde_json::json!({
        "schema": "engine-drift/fingerprints/v0",
        "window_frames": 16,
        "frame_count": frames,
        "domain": "motion-replay-cert/window/v0 (Resolved::windows)",
        "reference_reader": "reference-bvh-canon-0.1.0",
        "engine_reader": "bevy-headless-0.20.1",
        "reference_digests": ref_map,
        "bevy_digests": bevy_map,
        "divergence": {
            "identical": div.identical,
            "compared": div.compared,
            "first": div.first,
            "uncompared": div.uncompared,
        },
        "note": "window fingerprint = SHA-256 of the whole increment (every channel's value on every frame of the window); a run differing inside a window and back on the boundary value is visible here and invisible to boundary-only checkpoints",
    });
    fs::write(&out_path, serde_json::to_string_pretty(&doc).unwrap().as_bytes())
        .unwrap_or_else(|e| fail(format!("write {}: {}", out_path, e)));
    println!("drift-harness fingerprints: wrote {} ({} windows, identical={}, first={:?})", out_path, wa.len(), div.identical, div.first);
}

/// The window fingerprint IS the digest; emit its own hex (not a hash of it).
fn fingerprints_hexmap(m: &BTreeMap<u64, Digest>) -> serde_json::Map<String, serde_json::Value> {
    let mut out = serde_json::Map::new();
    for (k, d) in m {
        const HEX: &[u8; 16] = b"0123456789abcdef";
        let mut s = String::with_capacity(64);
        for b in d.iter() {
            s.push(HEX[(b >> 4) as usize] as char);
            s.push(HEX[(b & 0xf) as usize] as char);
        }
        out.insert(k.to_string(), serde_json::json!(s));
    }
    out
}

// ------------------------------------------------------------------ main

fn main() {
    let args: Vec<String> = std::env::args().collect();
    if args.len() < 2 {
        eprintln!("usage: drift-harness <measure|declare-band|verdicts> [args]");
        std::process::exit(2);
    }
    match args[1].as_str() {
        "measure" => cmd_measure(&args),
        "declare-band" => cmd_declare_band(&args),
        "fingerprints" => cmd_fingerprints(&args),
        "verdicts" => cmd_verdicts(&args),
        other => fail(format!("unknown subcommand {}", other)),
    }
}
