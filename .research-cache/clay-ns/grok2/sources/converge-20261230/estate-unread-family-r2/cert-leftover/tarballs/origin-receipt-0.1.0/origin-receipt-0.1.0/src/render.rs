//! Human-readable rendering: one plain-language line per cognition record,
//! with each justification's lateness verdict inline.

use honest_core::WhereMeasured;
use receipt_ledger::{digest_hex, Hlc};

use crate::chain::{CognitionChain, CognitionRecord};
use crate::kinds::CognitionPayload;
use crate::lateness::LatenessVerdict;

impl CognitionChain {
    /// The full human-readable trail: a header line, one plain-language line
    /// per record (with the lateness verdict for every justification), and a
    /// root footer.
    pub fn to_text(&self) -> String {
        let mut out = String::new();
        out.push_str("origin-receipt cognition chain\n");
        out.push_str(&format!(
            "genesis: sha256 {}\n",
            digest_hex(&self.anchor().genesis_sha256)
        ));
        for rec in self.iter() {
            out.push_str(&record_line(self, rec));
            out.push('\n');
        }
        let n = self.len();
        out.push_str(&format!(
            "root {} ({} {})\n",
            digest_hex(&self.root()),
            n,
            if n == 1 { "record" } else { "records" },
        ));
        out
    }
}

fn record_line(chain: &CognitionChain, rec: &CognitionRecord) -> String {
    let ts = Hlc(rec.receipt.timestamp_logical);
    let mut line = format!(
        "#{i} {actor} {kind}: {body}; at logical-time {phys}:{logic}; chain head {head}",
        i = rec.seq,
        actor = rec.receipt.actor,
        kind = rec.kind.action_kind(),
        body = body_line(chain, rec),
        phys = ts.physical_ms(),
        logic = ts.logical(),
        head = digest_hex(&rec.head),
    );
    if let Some(w) = rec.receipt.locus {
        line.push_str(&format!("; locus {}", locus_phrase(&w)));
    }
    line
}

fn body_line(chain: &CognitionChain, rec: &CognitionRecord) -> String {
    match rec.payload {
        CognitionPayload::Origin(p) => {
            let mut s = format!(
                "fired cell={} tick={} executor={}",
                p.cell, p.tick, p.executor
            );
            if let Some(c) = p.channel {
                s.push_str(&format!(", channel={c}"));
            }
            s.push_str(&format!("; state digest {}", digest_hex(&p.state_digest)));
            s
        }
        CognitionPayload::Ownership(p) => format!("claims origin #{}", p.origin.seq),
        CognitionPayload::Justification(p) => {
            let base = match p.origin {
                Some(r) => {
                    let mark = if p.post_hoc {
                        "post-hoc"
                    } else {
                        "not marked post-hoc"
                    };
                    format!("narrates origin #{} ({})", r.seq, mark)
                }
                None => "narrates with no origin reference".to_string(),
            };
            let lateness = chain
                .query_lateness(rec.seq)
                .map(LatenessVerdict::code)
                .unwrap_or("LATENESS-UNKNOWN");
            format!("{base}; lateness {lateness}")
        }
        CognitionPayload::Surprise(p) => format!(
            "expected {} differs from inferred {}",
            digest_hex(&p.expected_digest),
            digest_hex(&p.inferred_digest)
        ),
    }
}

fn locus_phrase(w: &WhereMeasured) -> String {
    match (w.channel, w.frame) {
        (Some(c), Some(f)) => format!("channel={c} frame={f}"),
        (Some(c), None) => format!("channel={c}"),
        (None, Some(f)) => format!("frame={f}"),
        (None, None) => "whole".to_string(),
    }
}
