//! The lateness oracle: was the justification honestly after the act?
//!
//! This module is the heart of the anti-confabulation primitive. A
//! justification's honesty is not a matter of narrative quality — it is a
//! matter of recorded causal order: the story must be provably later than
//! the act it explains, and the agent must have recorded that lateness
//! honestly (the post-hoc marker). A rationalization presented as
//! pre-rational verifies [`LatenessVerdict::Confabulated`], never
//! [`LatenessVerdict::Honest`].

use honest_core::{Refusal, Verdict};

/// Why a justification confabulates.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Hash)]
pub enum ConfabulationReason {
    /// The justification's logical timestamp is not strictly later than the
    /// origin's: the story is stamped at or before the act it explains.
    PreRationalTimestamp,
    /// The justification lacks the explicit post-hoc marker: the narrative
    /// is presented without recording that it was constructed after the act.
    MissingPostHocMarker,
    /// The justification's origin reference does not resolve to an origin
    /// record in the chain: the story cites an act that is not there.
    DanglingOriginRef,
}

impl ConfabulationReason {
    /// The stable wire code.
    pub const fn code(self) -> &'static str {
        match self {
            Self::PreRationalTimestamp => "CONFAB-PRE-RATIONAL-TIMESTAMP",
            Self::MissingPostHocMarker => "CONFAB-MISSING-POST-HOC",
            Self::DanglingOriginRef => "CONFAB-DANGLING-ORIGIN-REF",
        }
    }
}

impl core::fmt::Display for ConfabulationReason {
    fn fmt(&self, f: &mut core::fmt::Formatter<'_>) -> core::fmt::Result {
        f.write_str(self.code())
    }
}

/// The lateness verdict for one justification.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Hash)]
pub enum LatenessVerdict {
    /// The justification is provably later than the origin it references and
    /// carries the post-hoc marker: the lateness is honestly recorded.
    Honest,
    /// The justification is a rationalization presented as pre-rational:
    /// timestamp not strictly later than the origin's, marker missing, or
    /// reference dangling. NEVER honest — see
    /// [`CognitionChain::query_lateness`](crate::CognitionChain::query_lateness).
    Confabulated(ConfabulationReason),
    /// The justification links no origin at all: an ungrounded narrative.
    NoOrigin,
}

impl LatenessVerdict {
    /// The stable wire code.
    pub const fn code(self) -> &'static str {
        match self {
            Self::Honest => "LATENESS-HONEST",
            Self::Confabulated(_) => "LATENESS-CONFABULATED",
            Self::NoOrigin => "LATENESS-NO-ORIGIN",
        }
    }

    /// Map to an `honest_core` verdict, from the family's closed refusal
    /// vocabulary:
    ///
    /// - [`Self::Honest`] → [`Verdict::Accept`];
    /// - [`Self::Confabulated`] → [`Verdict::Refuse`] with
    ///   [`Refusal::Inconsistent`]: the story's claimed temporal relation
    ///   contradicts the chain's recorded order;
    /// - [`Self::NoOrigin`] → [`Verdict::Refuse`] with
    ///   [`Refusal::UncertifiedClaim`]: a claim that rests on no origin
    ///   receipt.
    pub const fn to_verdict(self) -> Verdict {
        match self {
            Self::Honest => Verdict::Accept,
            Self::Confabulated(_) => Verdict::Refuse {
                why: Refusal::Inconsistent,
                cert: None,
            },
            Self::NoOrigin => Verdict::Refuse {
                why: Refusal::UncertifiedClaim,
                cert: None,
            },
        }
    }
}

impl core::fmt::Display for LatenessVerdict {
    fn fmt(&self, f: &mut core::fmt::Formatter<'_>) -> core::fmt::Result {
        match self {
            Self::Honest => f.write_str("LATENESS-HONEST"),
            Self::Confabulated(r) => write!(f, "LATENESS-CONFABULATED ({})", r.code()),
            Self::NoOrigin => f.write_str("LATENESS-NO-ORIGIN"),
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn codes_are_stable() {
        assert_eq!(LatenessVerdict::Honest.code(), "LATENESS-HONEST");
        assert_eq!(
            LatenessVerdict::Confabulated(ConfabulationReason::PreRationalTimestamp).code(),
            "LATENESS-CONFABULATED"
        );
        assert_eq!(LatenessVerdict::NoOrigin.code(), "LATENESS-NO-ORIGIN");
        assert_eq!(
            ConfabulationReason::PreRationalTimestamp.code(),
            "CONFAB-PRE-RATIONAL-TIMESTAMP"
        );
        assert_eq!(
            ConfabulationReason::MissingPostHocMarker.code(),
            "CONFAB-MISSING-POST-HOC"
        );
        assert_eq!(
            ConfabulationReason::DanglingOriginRef.code(),
            "CONFAB-DANGLING-ORIGIN-REF"
        );
    }

    #[test]
    fn display_names_the_reason() {
        assert_eq!(LatenessVerdict::Honest.to_string(), "LATENESS-HONEST");
        assert_eq!(
            LatenessVerdict::Confabulated(ConfabulationReason::MissingPostHocMarker).to_string(),
            "LATENESS-CONFABULATED (CONFAB-MISSING-POST-HOC)"
        );
        assert_eq!(LatenessVerdict::NoOrigin.to_string(), "LATENESS-NO-ORIGIN");
    }
}
