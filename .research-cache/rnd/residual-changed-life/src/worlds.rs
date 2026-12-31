//! Constructed near-tag bandit. Not a published dianoia world.
//!
//! Observation, arm count, pull count, and reward magnitudes copy the
//! published bandit. Action tags of each even/odd pair differ by one bit.

use dianoia::dianoia_core::world::{one_hot, one_hot_bucket, world_id, Step, World, WorldRng};
use dianoia::dianoia_core::Obs;
use dianoia::Digest;

/// Arms in the constructed bandit.
pub const ARMS: usize = 8;

/// Pulls in one episode.
pub const PULLS: u32 = 64;

/// Win probability of a lucky arm (numerator, over 4).
pub const LUCKY_NUM: u64 = 3;

/// Win probability of an unlucky arm (numerator, over 4).
pub const PLAIN_NUM: u64 = 1;

/// Near-tag bandit: published rewards, paired action tags.
#[derive(Clone, Debug)]
pub struct NearTagBandit {
    seed: u64,
    lucky: [usize; 2],
    rng: WorldRng,
    pulls: u32,
    last_arm: u8,
    last_win: bool,
}

impl NearTagBandit {
    /// A near-tag bandit seeded by `seed`. Lucky arms use the published draw.
    pub fn new(seed: u64) -> NearTagBandit {
        let mut pick = WorldRng::new(seed, 7);
        let a = pick.below(ARMS as u64) as usize;
        let mut b = pick.below(ARMS as u64) as usize;
        if b == a {
            b = (b + 1) % ARMS;
        }
        NearTagBandit {
            seed,
            lucky: [a, b],
            rng: WorldRng::new(seed, 8),
            pulls: 0,
            last_arm: u8::MAX,
            last_win: false,
        }
    }

    /// The two lucky arms.
    pub const fn lucky_arms(&self) -> [usize; 2] {
        self.lucky
    }

    fn win_probability(&self, arm: usize) -> (u64, u64) {
        if self.lucky.contains(&arm) {
            (LUCKY_NUM, 4)
        } else {
            (PLAIN_NUM, 4)
        }
    }
}

/// Tag of arm `a`: even arm `2k` is `1 << (2k)`; odd arm adds the next bit.
pub fn near_tag(arm: usize) -> u32 {
    let k = (arm % ARMS) / 2;
    let even = 1u32 << (2 * k);
    if arm % 2 == 0 {
        even
    } else {
        even | (1u32 << (2 * k + 1))
    }
}

impl World for NearTagBandit {
    fn id(&self) -> Digest {
        world_id("near-tag-bandit", self.seed, &[ARMS as u64, PULLS as u64])
    }

    fn name(&self) -> &str {
        "near-tag-bandit"
    }

    fn observe(&self, out: &mut Obs) {
        one_hot_bucket(out, 0, 6, self.pulls);
        if self.last_win {
            out.set(6);
        }
        if self.last_arm != u8::MAX {
            one_hot(out, 7, ARMS, usize::from(self.last_arm));
        }
    }

    fn action_count(&self) -> u16 {
        if self.pulls >= PULLS {
            0
        } else {
            ARMS as u16
        }
    }

    fn action_tag(&self, a: u16) -> u32 {
        near_tag(a as usize)
    }

    fn act(&mut self, action: u16) -> Step {
        let arm = action as usize % ARMS;
        let (num, den) = self.win_probability(arm);
        let win = self.rng.coin(num, den);
        self.pulls += 1;
        self.last_arm = arm as u8;
        self.last_win = win;
        let reward = if win { 1 } else { -1 };
        if self.pulls >= PULLS {
            Step::terminal(reward)
        } else {
            Step::reward(reward)
        }
    }

    fn max_steps(&self) -> u32 {
        PULLS
    }

    fn begin_episode(&mut self, episode: u64) {
        self.rng = WorldRng::new(self.seed ^ (episode + 1), 8);
        self.pulls = 0;
        self.last_arm = u8::MAX;
        self.last_win = false;
    }
}

#[cfg(test)]
mod tests {
    use super::{near_tag, NearTagBandit, ARMS, PULLS};
    use dianoia::dianoia_worlds::Bandit;
    use dianoia::World;

    #[test]
    fn paired_tags_differ_by_one_bit() {
        for arm in (0..ARMS).step_by(2) {
            let even = near_tag(arm);
            let odd = near_tag(arm + 1);
            assert_eq!(even.count_ones(), 1);
            assert_eq!((even ^ odd).count_ones(), 1);
            assert_eq!(odd, even | (even << 1));
        }
    }

    #[test]
    fn constructed_id_differs_from_the_published_bandit() {
        let published = Bandit::new(1).id();
        assert_ne!(NearTagBandit::new(1).id(), published);
        assert_eq!(NearTagBandit::new(1).id(), NearTagBandit::new(1).id());
        assert_ne!(NearTagBandit::new(1).id(), NearTagBandit::new(2).id());
    }

    #[test]
    fn lucky_arms_match_the_published_draw() {
        for seed in 0..16 {
            assert_eq!(
                NearTagBandit::new(seed).lucky_arms(),
                Bandit::new(seed).lucky_arms()
            );
        }
    }

    #[test]
    fn episodes_end_after_sixty_four_pulls() {
        let mut world = NearTagBandit::new(3);
        for i in 0..PULLS {
            let last = world.act((i as u16) % ARMS as u16);
            if i + 1 == PULLS {
                assert!(last.terminal);
            }
        }
        assert_eq!(world.action_count(), 0);
    }
}
