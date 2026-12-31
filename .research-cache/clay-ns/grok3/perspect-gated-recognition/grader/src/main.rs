//! Grade writing-derived fields with perspect and emit noisy ASCII panels.
//!
//! The writing-to-sample bridge lives in `prepare_samples.py`. This binary
//! only runs the perspect battery and the perspect noise/ASCII path.

use perspect::encode::{CellEncoding, Glyph3x5, Hatch2x2, Hatch3x3, Threshold};
use perspect::field::{self, Sample};
use perspect::grade::{evaluate, GradeOptions};
use perspect::noise::apply_noise;
use perspect::panel::Layout;
use perspect::rng::Rng;
use perspect::sheet::ascii_panel;
use std::env;
use std::fs;
use std::io::{self, Write};
use std::path::{Path, PathBuf};

const NOISES: [f64; 5] = [0.00, 0.05, 0.15, 0.20, 0.30];

struct EncSpec {
    name: &'static str,
    layout: Layout,
    enc: Box<dyn CellEncoding>,
}

fn encodings() -> Vec<EncSpec> {
    vec![
        EncSpec {
            name: "threshold",
            layout: Layout::e5(),
            enc: Box::new(Threshold),
        },
        EncSpec {
            name: "hatched-2x2",
            layout: Layout::e5(),
            enc: Box::new(Hatch2x2),
        },
        EncSpec {
            name: "hatch3x3",
            layout: Layout::hatch3x3(),
            enc: Box::new(Hatch3x3),
        },
        EncSpec {
            name: "glyph3x5",
            layout: Layout::glyph3x5(),
            enc: Box::new(Glyph3x5),
        },
    ]
}

fn read_samples(path: &Path) -> io::Result<Vec<Sample>> {
    let text = fs::read_to_string(path)?;
    let mut out = Vec::new();
    for (lineno, line) in text.lines().enumerate() {
        let line = line.trim();
        if line.is_empty() || line.starts_with('#') {
            continue;
        }
        let parts: Vec<&str> = line.split_whitespace().collect();
        if parts.len() != 4 {
            return Err(io::Error::new(
                io::ErrorKind::InvalidData,
                format!("{}:{} expected 4 floats", path.display(), lineno + 1),
            ));
        }
        let parse = |s: &str| {
            s.parse::<f64>().map_err(|e| {
                io::Error::new(
                    io::ErrorKind::InvalidData,
                    format!("{}:{} {e}", path.display(), lineno + 1),
                )
            })
        };
        out.push(Sample {
            x: parse(parts[0])?,
            y: parse(parts[1])?,
            vx: parse(parts[2])?,
            vy: parse(parts[3])?,
        });
    }
    if out.is_empty() {
        return Err(io::Error::new(
            io::ErrorKind::InvalidData,
            format!("{} has no samples", path.display()),
        ));
    }
    Ok(out)
}

fn json_escape(s: &str) -> String {
    let mut out = String::from("\"");
    for c in s.chars() {
        match c {
            '"' => out.push_str("\\\""),
            '\\' => out.push_str("\\\\"),
            '\n' => out.push_str("\\n"),
            c => out.push(c),
        }
    }
    out.push('"');
    out
}

fn noise_tag(noise: f64) -> String {
    format!("{:.2}", noise)
}

fn grade_one(
    samples: &[Sample],
    spec: &EncSpec,
    noise: f64,
) -> perspect::grade::Report {
    let bandwidth = field::default_bandwidth(samples, &spec.layout.grid);
    let field = field::build(samples, bandwidth, &spec.layout.grid);
    let mut opts = GradeOptions::default();
    opts.noise = noise;
    evaluate(spec.enc.as_ref(), &field.labels, &spec.layout, &opts)
}

fn render_panel(
    samples: &[Sample],
    spec: &EncSpec,
    noise: f64,
    noise_seed: u64,
) -> String {
    let bandwidth = field::default_bandwidth(samples, &spec.layout.grid);
    let field = field::build(samples, bandwidth, &spec.layout.grid);
    let frames = spec.enc.render(&field.labels, &spec.layout);
    let mut rng = Rng::new(noise_seed);
    let noisy = apply_noise(&frames, noise, &mut rng);
    let mut body = String::new();
    for (i, frame) in noisy.iter().enumerate() {
        if noisy.len() > 1 {
            body.push_str(&format!("FRAME {i}\n"));
        }
        body.push_str(&ascii_panel(frame));
    }
    body
}

fn usage() -> ! {
    eprintln!(
        "usage:\n  perspect-gated-grader grade <samples-dir> <ladder.jsonl>\n  perspect-gated-grader render <samples-file> <encoding> <noise> <noise-seed> <panel.txt>"
    );
    std::process::exit(2);
}

fn cmd_grade(samples_dir: &Path, out_path: &Path) -> io::Result<()> {
    let mut files: Vec<PathBuf> = fs::read_dir(samples_dir)?
        .filter_map(|e| e.ok())
        .map(|e| e.path())
        .filter(|p| p.extension().and_then(|s| s.to_str()) == Some("samples"))
        .collect();
    files.sort();
    let mut out = fs::File::create(out_path)?;
    let specs = encodings();
    for path in files {
        let address = fs::read_to_string(path.with_extension("address"))
            .unwrap_or_else(|_| path.file_stem().unwrap().to_string_lossy().into_owned())
            .trim()
            .to_string();
        let samples = read_samples(&path)?;
        for spec in &specs {
            for noise in NOISES {
                let report = grade_one(&samples, spec, noise);
                writeln!(
                    out,
                    "{{\"address\":{},\"encoding\":{},\"noise\":{},\"accuracy_own\":{:.6},\"accuracy\":{:.6},\"directional_contrast\":{:.6},\"directional_contrast_clean\":{:.6},\"stroke_coverage\":{:.6},\"info_bits_per_frame\":{:.6},\"frames\":{},\"verdict\":{}}}",
                    json_escape(&address),
                    json_escape(spec.name),
                    noise_tag(noise),
                    report.accuracy_own,
                    report.accuracy,
                    report.directional_contrast,
                    report.directional_contrast_clean,
                    report.stroke_coverage,
                    report.info_bits_per_frame,
                    report.frames,
                    json_escape(&report.verdict.to_string()),
                )?;
                eprintln!(
                    "graded {} {} noise={} verdict={} acc_own={:.3} contrast={:.3}",
                    address,
                    spec.name,
                    noise_tag(noise),
                    report.verdict,
                    report.accuracy_own,
                    report.directional_contrast
                );
            }
        }
    }
    Ok(())
}

fn find_spec(name: &str) -> EncSpec {
    encodings()
        .into_iter()
        .find(|s| s.name == name)
        .unwrap_or_else(|| {
            eprintln!("unknown encoding {name}");
            std::process::exit(2);
        })
}

fn cmd_render(
    samples_file: &Path,
    encoding: &str,
    noise: f64,
    noise_seed: u64,
    out_path: &Path,
) -> io::Result<()> {
    let samples = read_samples(samples_file)?;
    let spec = find_spec(encoding);
    let panel = render_panel(&samples, &spec, noise, noise_seed);
    if let Some(parent) = out_path.parent() {
        fs::create_dir_all(parent)?;
    }
    fs::write(out_path, panel)?;
    Ok(())
}

fn main() {
    let args: Vec<String> = env::args().collect();
    if args.len() < 2 {
        usage();
    }
    let result = match args[1].as_str() {
        "grade" if args.len() == 4 => cmd_grade(Path::new(&args[2]), Path::new(&args[3])),
        "render" if args.len() == 7 => {
            let noise: f64 = args[4].parse().unwrap_or_else(|_| usage());
            let seed: u64 = args[5].parse().unwrap_or_else(|_| usage());
            cmd_render(
                Path::new(&args[2]),
                &args[3],
                noise,
                seed,
                Path::new(&args[6]),
            )
        }
        _ => usage(),
    };
    if let Err(e) = result {
        eprintln!("{e}");
        std::process::exit(1);
    }
}
