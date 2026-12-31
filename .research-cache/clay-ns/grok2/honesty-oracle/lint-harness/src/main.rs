//! Read one CVL1 file, run constraint-vacuity-lint, print the stable report.
//! Exit 0 Clean, 1 Vacuous, 2 Undecidable or unreadable. Fail closed.

#![forbid(unsafe_code)]

use constraint_vacuity_lint::{lint, parse_set, render_report, LintVerdict};
use std::env;
use std::fs;
use std::process;

fn main() {
    let path = match env::args().nth(1) {
        Some(p) => p,
        None => {
            eprintln!("usage: honesty-lint-harness <cvl1.json>");
            process::exit(2);
        }
    };
    let text = match fs::read_to_string(&path) {
        Ok(t) => t,
        Err(e) => {
            eprintln!("unreadable: {e}");
            process::exit(2);
        }
    };
    let set = match parse_set(&text) {
        Ok(s) => s,
        Err(e) => {
            eprintln!("parse: {e}");
            process::exit(2);
        }
    };
    let report = lint(&set);
    print!("{}", render_report(&set, &report));
    match report.verdict() {
        LintVerdict::Clean => process::exit(0),
        LintVerdict::Vacuous => process::exit(1),
        LintVerdict::Undecidable => process::exit(2),
    }
}
