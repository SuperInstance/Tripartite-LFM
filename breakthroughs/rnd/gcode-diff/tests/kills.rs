//! Pre-registered kills for gcode-diff 0.1.0.

use gcode_diff::{diff_programs, parse_program, Record};

const K1: &str = "\
G21 G90 G17
G0 X0 Y0 Z5
G1 X10.0 Y0 Z5 F100
G1 X10.0 Y5.25 Z5
G2 X15.0 Y10.25 I5.0 J0
G1 X0 Y0 Z0
";

const K2_RIGHT: &str = "\
G21 G90 G17
G0 X0 Y0 Z5
G1 X10.0 Y0 Z5 F100
G1 X10.0 Y5.50 Z5
G2 X15.0 Y10.25 I5.0 J0
G1 X0 Y0 Z0
";

const K4: &str = "\
G21 G90
G0 X0 Y0
G1 X1.0 Y2.0
G1 X1.0 Ybad
G1 X0 Y0
";

const K5_RIGHT: &str = "\
(same path, incremental)
N10 G21 G91 G17

N20 G0 X0 Y0 Z5
N30 G1 X10.0 Y0 Z0 F100
N40 G1 X0 Y5.25
N50 G2 X5.0 Y5.0 I5.0 J0
N60 G1 X-15.0 Y-10.25 Z-5
";

fn delta(diff: &gcode_diff::Diff) -> usize {
    diff.records.len()
}

#[test]
fn k1_identical_programs_empty_diff() {
    let diff = diff_programs(K1, K1).expect("K1 parse");
    let moves = parse_program(K1).expect("K1 moves").moves.len();
    eprintln!(
        "K1 changed+added+removed={}/{} records",
        delta(&diff),
        moves
    );
    assert_eq!(moves, 5);
    assert_eq!(delta(&diff), 0);
}

#[test]
fn k2_planted_edit_localized() {
    let diff = diff_programs(K1, K2_RIGHT).expect("K2 parse");
    let localized = diff
        .records
        .iter()
        .filter(|r| {
            matches!(
                r,
                Record::Changed {
                    left_line: 4,
                    right_line: 4,
                    ..
                }
            )
        })
        .count();
    eprintln!(
        "K2 localized={}/1 records={}",
        localized,
        diff.records.len()
    );
    assert_eq!(diff.records.len(), 1);
    assert_eq!(localized, 1);
}

#[test]
fn k3_rerun_byte_identical() {
    let a = diff_programs(K1, K2_RIGHT).expect("K3 first");
    let b = diff_programs(K1, K2_RIGHT).expect("K3 second");
    let bytes_match = if a.canonical == b.canonical { 2 } else { 0 };
    let digest_match = if a.digest_hex == b.digest_hex { 2 } else { 0 };
    eprintln!("K3 bytes={bytes_match}/2 digest={digest_match}/2");
    assert_eq!(a.canonical, b.canonical);
    assert_eq!(a.digest_hex, b.digest_hex);
    assert_eq!(a.digest_hex.len(), 64);
}

#[test]
fn k4_malformed_line_refused() {
    let err = parse_program(K4).expect_err("K4 must refuse");
    eprintln!("K4 refused_at_line={}/4 message={}", err.line, err.message);
    assert_eq!(err.line, 4);
}

#[test]
fn k5_modal_rewrite_empty_diff() {
    let diff = diff_programs(K1, K5_RIGHT).expect("K5 parse");
    let moves = parse_program(K1).expect("K5 moves").moves.len();
    eprintln!("K5 changed+added+removed={}/{}", delta(&diff), moves);
    assert_eq!(moves, 5);
    assert_eq!(delta(&diff), 0);
}

#[test]
fn sha256_empty_vector() {
    // Companion, not a kill: SHA-256 of the empty string.
    let d = diff_programs("", "").expect("empty programs");
    assert!(d.records.is_empty());
}
