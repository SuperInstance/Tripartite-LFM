//! Signed Q32.32 fixed point on two 32-bit limbs (no i128/u128).
//!
//! A [`Q32`] value is a signed 64-bit two's-complement integer split into two
//! 32-bit limbs `{ lo, hi }`; the numeric value is `bits / 2^32`.
//!
//! The add/sub of a 32-bit fractional addend uses explicit 32-bit
//! carry/borrow and **wraps** on overflow — the Cortex-M33-mirroring core that
//! the published `ternary-engine-q32` crate reproduces bit-exactly. The CUDA
//! kernels reproduce the *same* limb carry with `add.cc`/`addc` and
//! `sub.cc`/`subc`.

/// Signed Q32.32 value stored as two 32-bit limbs.
#[derive(Clone, Copy, PartialEq, Eq, Debug, Default)]
pub struct Q32 {
    /// Low 32 bits (fractional part plus low integer bits).
    pub lo: u32,
    /// High 32 bits (signed integer part, two's complement).
    pub hi: u32,
}

impl Q32 {
    /// The zero value.
    pub const ZERO: Q32 = Q32 { lo: 0, hi: 0 };

    /// Reinterpret a 64-bit two's-complement bit pattern.
    pub const fn from_bits(bits: u64) -> Q32 {
        Q32 {
            lo: bits as u32,
            hi: (bits >> 32) as u32,
        }
    }

    /// The 64-bit two's-complement bit pattern.
    pub const fn to_bits(self) -> u64 {
        ((self.hi as u64) << 32) | self.lo as u64
    }

    /// `self += f` where `f` is a 32-bit fractional addend. Explicit 32-bit
    /// carry; **wrapping**.
    #[inline]
    pub fn add_frac(&mut self, f: u32) {
        let lo = self.lo.wrapping_add(f);
        let carry = (lo < self.lo) as u32;
        self.lo = lo;
        self.hi = self.hi.wrapping_add(carry);
    }

    /// `self -= f` where `f` is a 32-bit fractional addend. Explicit 32-bit
    /// borrow; **wrapping**.
    #[inline]
    pub fn sub_frac(&mut self, f: u32) {
        let lo = self.lo;
        let borrow = (lo < f) as u32;
        self.lo = lo.wrapping_sub(f);
        self.hi = self.hi.wrapping_sub(borrow);
    }

    /// Limb-wise two's-complement add; **wrapping**.
    pub const fn wrapping_add(self, o: Q32) -> Q32 {
        let lo = self.lo.wrapping_add(o.lo);
        let carry = (lo < self.lo) as u32;
        Q32 {
            lo,
            hi: self.hi.wrapping_add(o.hi).wrapping_add(carry),
        }
    }

    /// Limb-wise two's-complement sub; **wrapping**.
    pub const fn wrapping_add_neg(self, o: Q32) -> Q32 {
        let lo = self.lo.wrapping_sub(o.lo);
        let borrow = (self.lo < o.lo) as u32;
        Q32 {
            lo,
            hi: self.hi.wrapping_sub(o.hi).wrapping_sub(borrow),
        }
    }
}
