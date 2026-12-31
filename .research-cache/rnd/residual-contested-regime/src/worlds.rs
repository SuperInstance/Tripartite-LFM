//! Constructed contested bandits. Not published dianoia worlds.
//!
//! Both copy the published bandit observation and action tags: 8 arms,
//! 64 pulls, dense ±1, observation bits for pull bucket, last win, and
//! last arm. The world name differs, so the facet id differs.

use dianoia::dianoia_core::world::{one_hot, one_hot_bucket, world_id, Step, World, WorldRng};
use dianoia::dianoia_core::Obs;
use dianoia::Digest;

/// Arms in the constructed bandits.
pub const ARMS: usize = 8;

/// Pulls in one episode.
pub const PULLS: u32 = 64;

/// Flat bandit: every arm wins with probability 1/2.
#[derive(Clone, Debug)]
pub struct FlatBandit {
    seed: u64,
    rng: WorldRng,
    pulls: u32,
    last_arm: u8,
    last_win: bool,
}

impl FlatBandit {
    /// A flat bandit seeded by `seed`. The seed changes the coin stream.
    pub fn new(seed: u64) -> FlatBandit {
        FlatBandit {
            seed,
            rng: WorldRng::new(seed, 8),
            pulls: 0,
            last_arm: u8::MAX,
            last_win: false,
        }
    }
}

impl World for FlatBandit {
    fn id(&self) -> Digest {
        world_id("flat-bandit", self.seed, &[ARMS as u64, PULLS as u64])
    }

    fn name(&self) -> &str {
        "flat-bandit"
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
        1u32 << (a as usize % ARMS)
    }

    fn act(&mut self, action: u16) -> Step {
        let win = self.rng.coin(1, 2);
        self.pulls += 1;
        self.last_arm = (action as usize % ARMS) as u8;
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

/// Near bandit: two seed-chosen arms win 5/8, the other six win 4/8.
#[derive(Clone, Debug)]
pub struct NearBandit {
    seed: u64,
    favoured: [usize; 2],
    rng: WorldRng,
    pulls: u32,
    last_arm: u8,
    last_win: bool,
}

impl NearBandit {
    /// A near bandit seeded by `seed`. Favoured arms use the published
    /// bandit draw.
    pub fn new(seed: u64) -> NearBandit {
        let mut pick = WorldRng::new(seed, 7);
        let a = pick.below(ARMS as u64) as usize;
        let mut b = pick.below(ARMS as u64) as usize;
        if b == a {
            b = (b + 1) % ARMS;
        }
        NearBandit {
            seed,
            favoured: [a, b],
            rng: WorldRng::new(seed, 8),
            pulls: 0,
            last_arm: u8::MAX,
            last_win: false,
        }
    }

    /// The two favoured arms.
    pub const fn favoured_arms(&self) -> [usize; 2] {
        self.favoured
    }

    fn win_probability(&self, arm: usize) -> (u64, u64) {
        if self.favoured.contains(&arm) {
            (5, 8)
        } else {
            (4, 8)
        }
    }
}

impl World for NearBandit {
    fn id(&self) -> Digest {
        world_id("near-bandit", self.seed, &[ARMS as u64, PULLS as u64])
    }

    fn name(&self) -> &str {
        "near-bandit"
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
        1u32 << (a as usize % ARMS)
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
    use super::{FlatBandit, NearBandit, ARMS, PULLS};
    use dianoia::dianoia_worlds::Bandit;
    use dianoia::World;

    #[test]
    fn constructed_ids_differ_from_the_published_bandit() {
        let published = Bandit::new(1).id();
        assert_ne!(FlatBandit::new(1).id(), published);
        assert_ne!(NearBandit::new(1).id(), published);
        assert_ne!(FlatBandit::new(1).id(), NearBandit::new(1).id());
        assert_eq!(FlatBandit::new(1).id(), FlatBandit::new(1).id());
        assert_ne!(FlatBandit::new(1).id(), FlatBandit::new(2).id());
    }

    #[test]
    fn near_favoured_arms_match_the_published_draw() {
        for seed in 0..16 {
            assert_eq!(
                NearBandit::new(seed).favoured_arms(),
                Bandit::new(seed).lucky_arms()
            );
        }
    }

    #[test]
    fn episodes_end_after_sixty_four_pulls() {
        let mut flat = FlatBandit::new(3);
        let mut near = NearBandit::new(3);
        for i in 0..PULLS {
            let a = (i as u16) % ARMS as u16;
            let last_flat = flat.act(a);
            let last_near = near.act(a);
            if i + 1 == PULLS {
                assert!(last_flat.terminal);
                assert!(last_near.terminal);
            }
        }
        assert_eq!(flat.action_count(), 0);
        assert_eq!(near.action_count(), 0);
    }
}
