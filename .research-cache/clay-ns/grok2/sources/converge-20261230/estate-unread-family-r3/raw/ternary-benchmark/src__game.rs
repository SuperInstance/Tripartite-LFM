//! Ternary iterated game: a three-choice generalisation of the iterated
//! prisoner's dilemma.
//!
//! "Ternary" here refers to the three available choices: **Cooperate**,
//! **Defect**, and **Withhold**. A [`TernaryStrategy`] is a memory-1 policy:
//! one opening move plus one response for each possible opponent move, packed
//! into four response slots.

/// A single ternary choice available to a player.
///
/// The [`index()`](TernaryChoice::index) values are stable and are used by
/// [`TernaryStrategy::encode`] / [`TernaryStrategy::decode`].
#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash)]
pub enum TernaryChoice {
    /// Cooperate: mutual-benefit move (index 0).
    Cooperate,
    /// Defect: exploit move (index 1).
    Defect,
    /// Withhold: abstain / do-nothing move (index 2).
    Withhold,
}

impl TernaryChoice {
    /// Stable numeric index in `0..=2`, used for bit-packing strategies.
    pub const fn index(self) -> usize {
        match self {
            TernaryChoice::Cooperate => 0,
            TernaryChoice::Defect => 1,
            TernaryChoice::Withhold => 2,
        }
    }

    /// All three choices, in index order.
    pub const fn all() -> [TernaryChoice; 3] {
        [
            TernaryChoice::Cooperate,
            TernaryChoice::Defect,
            TernaryChoice::Withhold,
        ]
    }

    /// Inverse of [`index`](Self::index). Any value outside `0..=2` maps to
    /// [`Withhold`](TernaryChoice::Withhold), so decoding arbitrary bits never
    /// panics.
    pub const fn from_index(i: usize) -> Self {
        match i {
            0 => TernaryChoice::Cooperate,
            1 => TernaryChoice::Defect,
            _ => TernaryChoice::Withhold,
        }
    }
}

/// A memory-1 iterated-game strategy with exactly four response slots:
///
/// | slot | meaning                                   |
/// |------|-------------------------------------------|
/// | 0    | opening move (round 0)                     |
/// | 1    | response to opponent's previous *Cooperate* |
/// | 2    | response to opponent's previous *Defect*    |
/// | 3    | response to opponent's previous *Withhold*  |
///
/// The four trits are bit-packed two bits each (LSB first) by [`encode`](Self::encode).
#[derive(Debug, Clone, PartialEq, Eq, Hash)]
pub struct TernaryStrategy {
    /// The four response slots, in the order described above.
    pub responses: [TernaryChoice; 4],
}

impl TernaryStrategy {
    /// Create a strategy from its four response slots.
    pub const fn new(responses: [TernaryChoice; 4]) -> Self {
        Self { responses }
    }

    /// Pack the four trits into a `u32` (two bits per trit, slot 0 in the LSBs).
    /// Only the low 8 bits are used.
    pub fn encode(&self) -> u32 {
        let mut v = 0u32;
        for (i, c) in self.responses.iter().enumerate() {
            v |= (c.index() as u32) << (i * 2);
        }
        v
    }

    /// Decode a packed `u32`. The two-bit groups `0b11` (which is not a valid
    /// trit) are mapped to [`Withhold`](TernaryChoice::Withhold), so any `u32`
    /// decodes without panicking.
    pub fn decode(val: u32) -> Self {
        let mut responses = [TernaryChoice::Cooperate; 4];
        for (i, r) in responses.iter_mut().enumerate() {
            let bits = ((val >> (i * 2)) & 0b11) as usize;
            *r = TernaryChoice::from_index(bits);
        }
        Self { responses }
    }
}

/// Symmetric payoff for a single encounter. Row = player `a`, column = player
/// `b`; returns `(payoff_a, payoff_b)`.
///
/// This extends the classic prisoner's dilemma (T=5, R=3, P=1, S=0) with a
/// neutral *Withhold* move:
///
/// ```text
///           b:Cooperate   b:Defect    b:Withhold
/// a:Cooperate  (3, 3)       (0, 5)      (2, 2)
/// a:Defect     (5, 0)       (1, 1)      (2, 0)
/// a:Withhold   (2, 2)       (0, 2)      (1, 1)
/// ```
pub fn ternary_payoff(a: TernaryChoice, b: TernaryChoice) -> (f64, f64) {
    use TernaryChoice::*;
    match (a, b) {
        (Cooperate, Cooperate) => (3.0, 3.0),
        (Cooperate, Defect) => (0.0, 5.0),
        (Cooperate, Withhold) => (2.0, 2.0),
        (Defect, Cooperate) => (5.0, 0.0),
        (Defect, Defect) => (1.0, 1.0),
        (Defect, Withhold) => (2.0, 0.0),
        (Withhold, Cooperate) => (2.0, 2.0),
        (Withhold, Defect) => (0.0, 2.0),
        (Withhold, Withhold) => (1.0, 1.0),
    }
}

/// Play `rounds` rounds of the iterated ternary game between two memory-1
/// strategies and return the cumulative `(score_a, score_b)`.
///
/// Round 0 uses each strategy's opening move (`responses[0]`). Every subsequent
/// round selects the response indexed by `1 + opponent_previous_move.index()`.
pub fn play_iterated(a: &TernaryStrategy, b: &TernaryStrategy, rounds: usize) -> (f64, f64) {
    let mut score_a = 0.0;
    let mut score_b = 0.0;

    // Round 0: opening moves.
    let mut prev_a = a.responses[0];
    let mut prev_b = b.responses[0];
    if rounds > 0 {
        let (pa, pb) = ternary_payoff(prev_a, prev_b);
        score_a += pa;
        score_b += pb;
    }

    // Rounds 1..: respond to the opponent's previous move.
    for _ in 1..rounds {
        let move_a = a.responses[1 + prev_b.index()];
        let move_b = b.responses[1 + prev_a.index()];
        let (pa, pb) = ternary_payoff(move_a, move_b);
        score_a += pa;
        score_b += pb;
        prev_a = move_a;
        prev_b = move_b;
    }

    (score_a, score_b)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn payoff_matrix_is_symmetric() {
        // The documented matrix must be symmetric: payoff(a,b) == swapped payoff(b,a).
        for &a in &TernaryChoice::all() {
            for &b in &TernaryChoice::all() {
                let (pa, pb) = ternary_payoff(a, b);
                let (pb2, pa2) = ternary_payoff(b, a);
                assert_eq!(pa, pa2, "asymmetry at ({a:?},{b:?})");
                assert_eq!(pb, pb2);
            }
        }
    }

    #[test]
    fn encode_decode_roundtrip_all_strategies() {
        // Every one of the 3^4 = 81 strategies must survive encode -> decode.
        for c0 in TernaryChoice::all() {
            for c1 in TernaryChoice::all() {
                for c2 in TernaryChoice::all() {
                    for c3 in TernaryChoice::all() {
                        let s = TernaryStrategy::new([c0, c1, c2, c3]);
                        assert_eq!(s, TernaryStrategy::decode(s.encode()));
                    }
                }
            }
        }
    }

    #[test]
    fn decode_of_invalid_trit_is_withhold() {
        // 0b11 groups are not valid trits and must map to Withhold, not panic.
        let s = TernaryStrategy::decode(0b11_11_11_11);
        assert_eq!(s.responses, [TernaryChoice::Withhold; 4]);
    }

    #[test]
    fn mutual_cooperation_rewards_equally() {
        let c = TernaryStrategy::new([TernaryChoice::Cooperate; 4]);
        let (a, b) = play_iterated(&c, &c, 100);
        assert_eq!(a, b);
        assert_eq!(a, 100.0 * 3.0);
    }

    #[test]
    fn zero_rounds_is_zero_score() {
        let s = TernaryStrategy::new([TernaryChoice::Defect; 4]);
        assert_eq!(play_iterated(&s, &s, 0), (0.0, 0.0));
    }
}
