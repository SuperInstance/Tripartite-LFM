#![no_std]
#![forbid(unsafe_code)]
#![deny(missing_docs)]

//! inverse-pull: the inverse-pull query engine for cut-and-project
//! quasilattices, rebuilt under house arithmetic law from the reference spec
//! `.research-cache/algebraic-ai/src-inverse-pull.md` (see README.md for what
//! the reference got right and wrong, and RESULTS-P02.md for asked-vs-measured).
//!
//! Instead of inflating a generation tree, a physical query is lifted into
//! Z^N, its 3^N immediate ternary neighbors are deflated G generations through
//! the exact inverse companion (zero division, |c0| = 1), and the perpendicular
//! shadow is tested against the acceptance window in checked Q32.32.
//!
//! House law additions over the reference:
//! * every `wrapping_*` is replaced by checked arithmetic; overflow is a typed
//!   error carrying the generation depth reached (`Error::DepthOverflow`), so
//!   the AUDIT-M4 wrap bound (g_max = 46 i32 / 92 i64 at lambda = phi) is
//!   visible at runtime instead of silent;
//! * a REFUSE band: when the perpendicular shadow norm lies within a declared
//!   margin of the window radius, the engine returns typed
//!   `Verdict::BoundaryUncertain` with the exact squared gap as data — never a
//!   silent flip. Motivation: AUDIT-M4 / E3 measured detection 100% for
//!   internal s < 0.6 and 0% for s >= 0.7; the window test carries no
//!   information near the boundary.
//!
//! Zero third-party dependencies. The Q32.32 type and the 2-bit trit packing
//! are minimal in-crate reimplementations of the published
//! `ternary-engine-q32` 0.1.0 conventions (parity note in `q32` and `ternary`
//! module docs); the published crate wraps, this crate checks.

#[cfg(test)]
extern crate std;

pub mod pull;
pub mod q32;
pub mod ring;
pub mod ternary;

/// Typed errors. Nothing in the library panics on arithmetic: overflow is
/// reported with the generation depth reached, never wrapped.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Error {
    /// A checked ring operation overflowed the limb width at deflation/inflation
    /// depth `depth` (steps completed before the failing step). This is the
    /// runtime-visible g_max of AUDIT-M4: silent wrap becomes a typed stop.
    DepthOverflow {
        /// Generation depth reached (number of successful steps before overflow).
        depth: u32,
    },
    /// A checked Q32 operation overflowed the Q32.32 range during lifting or
    /// projection at generation depth `depth`.
    Q32Overflow {
        /// Generation depth reached when the projection overflowed.
        depth: u32,
    },
    /// The lift (physical query -> nearest lattice point) overflowed or left
    /// the i32 lattice range.
    LiftOverflow,
    /// Specification violates a structural bound (N > MAX_DIM_N, D > MAX_DEG_D,
    /// N > 6 for ternary enumeration, |c0| != 1, D < 1, phys_d > N).
    BadSpec,
}

impl core::fmt::Display for Error {
    fn fmt(&self, f: &mut core::fmt::Formatter<'_>) -> core::fmt::Result {
        match self {
            Error::DepthOverflow { depth } => {
                write!(f, "ring arithmetic overflow at generation depth {}", depth)
            }
            Error::Q32Overflow { depth } => {
                write!(f, "Q32 projection overflow at generation depth {}", depth)
            }
            Error::LiftOverflow => f.write_str("lift overflow"),
            Error::BadSpec => f.write_str("invalid inverse-pull specification"),
        }
    }
}
