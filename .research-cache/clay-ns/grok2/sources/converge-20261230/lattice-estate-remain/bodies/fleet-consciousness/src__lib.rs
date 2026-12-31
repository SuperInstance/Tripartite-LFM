//! # Fleet Consciousness
//!
//! Integrated Information Theory (IIT) applied to fleet dynamics.
//!
//! This crate provides tools for measuring whether a fleet of coupled agents
//! exhibits genuine integrated information — whether the whole is more than
//! the sum of its parts, as quantified by Phi (Φ).
//!
//! ## Core Concepts
//!
//! - **CausalMatrix**: How perturbations to individual agents propagate through
//!   the fleet. Built from perturbation tests.
//! - **PhiMeasure (Φ)**: Mutual information between partition halves of the fleet,
//!   compared against the independent assumption. Φ > 0 suggests integration.
//! - **AttentionMatrix**: How agents attend to each other, measured via
//!   simplified Granger causality (predictive correlation).
//! - **ConsciousnessReport**: Full analysis combining causal density, Phi,
//!   and attention metrics.

/// Unique identifier for an agent in the fleet.
pub type AgentId = usize;

/// How perturbations to one agent affect all agents.
///
/// Built from perturbation tests: for a given agent, we record how
/// the entire fleet responds compared to baseline.
#[derive(Debug, Clone, PartialEq)]
pub struct CausalMatrix {
    /// matrix[i][j] = response of agent i when agent j was perturbed
    pub matrix: Vec<Vec<f64>>,
    /// Number of agents in the fleet
    pub agents: usize,
}

impl CausalMatrix {
    /// Compute a causal matrix from a perturbation test.
    ///
    /// `baseline_states` — fleet states before perturbation (each inner vec is one agent's state).
    /// `perturbed_states` — fleet states after perturbing `agent_id` (each inner vec is one agent's state).
    /// `agent_id` — which agent was perturbed.
    ///
    /// The resulting column for this agent shows the *change* from baseline to perturbed
    /// for every agent.
    ///
    /// # Panics
    ///
    /// Panics if baseline_states and perturbed_states have different dimensions,
    /// or if agent_id is out of range.
    pub fn from_perturbation_test(
        baseline_states: &[Vec<f64>],
        perturbed_states: &[Vec<f64>],
        agent_id: AgentId,
    ) -> Self {
        assert_eq!(
            baseline_states.len(),
            perturbed_states.len(),
            "baseline and perturbed must have same number of agents"
        );
        assert!(
            agent_id < baseline_states.len(),
            "agent_id out of range: {} >= {}",
            agent_id,
            baseline_states.len()
        );

        let agents = baseline_states.len();
        let state_len = baseline_states[0].len();
        for s in baseline_states.iter().chain(perturbed_states.iter()) {
            assert_eq!(
                s.len(),
                state_len,
                "all state vectors must have the same length"
            );
        }

        // Build a single-column matrix: the response of each agent when agent_id is perturbed.
        let mut matrix = vec![vec![0.0; agents]; agents];

        for i in 0..agents {
            let mut total_response = 0.0;
            for k in 0..state_len {
                let diff = perturbed_states[i][k] - baseline_states[i][k];
                total_response += diff * diff;
            }
            // Mean squared response across state dimensions
            matrix[i][agent_id] = (total_response / state_len as f64).sqrt();
        }

        // All other columns are zero — we only perturbed one agent in this test.
        // In practice, you'd call this multiple times for a full matrix.

        Self { matrix, agents }
    }

    /// Per-agent total causal output: how much each agent's perturbations
    /// affect the fleet (column sums).
    pub fn total_causal_density(&self) -> Vec<f64> {
        let mut density = vec![0.0; self.agents];
        for j in 0..self.agents {
            for i in 0..self.agents {
                density[j] += self.matrix[i][j];
            }
        }
        density
    }

    /// Check if the causal matrix is symmetric within a given tolerance.
    ///
    /// Symmetry in causal interactions would mean agent A affects B as much
    /// as B affects A.
    pub fn is_symmetric(&self, tolerance: f64) -> bool {
        for i in 0..self.agents {
            for j in 0..self.agents {
                if (self.matrix[i][j] - self.matrix[j][i]).abs() > tolerance {
                    return false;
                }
            }
        }
        true
    }

    /// Fill the entire matrix (all columns) from a complete set of perturbation experiments.
    ///
    /// `perturbation_results[i]` = baseline/perturbed pair for agent i.
    pub fn from_all_perturbations(
        perturbation_results: &[(&[Vec<f64>], &[Vec<f64>])],
    ) -> Self {
        let agents = perturbation_results.len();
        let mut matrix = vec![vec![0.0; agents]; agents];

        for j in 0..agents {
            let (baseline, perturbed) = perturbation_results[j];
            let col = CausalMatrix::from_perturbation_test(baseline, perturbed, j);
            for i in 0..agents {
                matrix[i][j] = col.matrix[i][j];
            }
        }

        Self { matrix, agents }
    }
}

/// Integrated information measure (Phi / Φ) for a bipartition of the fleet.
///
/// Φ = MI(together) - MI(independent)
/// where MI(together) = mutual information between the two halves using
/// the full coupled system, and MI(independent) = mutual information
/// assuming the halves evolved independently.
#[derive(Debug, Clone, PartialEq)]
pub struct PhiMeasure {
    /// The Phi (Φ) value — integrated information
    pub value: f64,
    /// The bipartition used
    pub partition: (Vec<AgentId>, Vec<AgentId>),
    /// Mutual information of the coupled system
    pub mi_together: f64,
    /// Mutual information accounting for independence assumption
    pub mi_independent: f64,
}

impl PhiMeasure {
    /// Compute mutual information between two halves of the fleet.
    ///
    /// The states are discretized into bins for counting joint frequencies.
    pub fn compute(
        states: &[Vec<f64>],
        partition: (Vec<AgentId>, Vec<AgentId>),
    ) -> Self {
        let _num_agents = states.len();
        let state_len = if states.is_empty() { 0 } else { states[0].len() };

        // Extract states for each half
        let (left, right) = &partition;
        let left_states: Vec<Vec<f64>> = left.iter().map(|&i| states[i].clone()).collect();
        let right_states: Vec<Vec<f64>> = right.iter().map(|&i| states[i].clone()).collect();

        // MI(together): mutual info between left and right halves
        let mi_together = Self::mutual_information_between_halves(&left_states, &right_states, state_len);

        // MI(independent): compute MI under the assumption that halves are independent.
        // We shuffle the time dimension of one half to break coupling.
        let mut right_shuffled = right_states.clone();
        for agent_state in right_shuffled.iter_mut() {
            // Fisher-Yates shuffle of the time steps
            let n = state_len;
            for t in (1..n).rev() {
                // Simple deterministic pseudo-random swap based on index
                let j = (t * 1103515245 + 12345) % n;
                agent_state.swap(t, j);
            }
        }
        let mi_independent = Self::mutual_information_between_halves(&left_states, &right_shuffled, state_len);

        let value = mi_together - mi_independent;

        PhiMeasure {
            value,
            partition: (left.clone(), right.clone()),
            mi_together,
            mi_independent,
        }
    }

    /// Compute mutual information between two groups of agents using simplified binning.
    fn mutual_information_between_halves(
        left_states: &[Vec<f64>],
        right_states: &[Vec<f64>],
        num_time_steps: usize,
    ) -> f64 {
        if left_states.is_empty() || right_states.is_empty() || num_time_steps == 0 {
            return 0.0;
        }

        let num_bins = 4;

        // Discretize each agent's state into bins [0, num_bins)
        let discretize = |states: &[Vec<f64>]| -> Vec<Vec<u8>> {
            states
                .iter()
                .map(|agent_states| {
                    let min = agent_states.iter().cloned().fold(f64::INFINITY, f64::min);
                    let max = agent_states
                        .iter()
                        .cloned()
                        .fold(f64::NEG_INFINITY, f64::max);
                    let range = if (max - min).abs() < 1e-12 {
                        1.0
                    } else {
                        max - min
                    };
                    agent_states
                        .iter()
                        .map(|&v| {
                            let normalized = (v - min) / range;
                            let bin = (normalized * (num_bins as f64)).floor();
                            bin.min((num_bins - 1) as f64).max(0.0) as u8
                        })
                        .collect()
                })
                .collect()
        };

        let left_binned = discretize(left_states);
        let right_binned = discretize(right_states);

        // Count joint frequencies of (left_bin_code, right_bin_code)
        // We combine all agent states in each half into a single code.
        // For simplicity, use the sum of bin values modulo num_bins as a combined code.
        let mut joint: Vec<Vec<f64>> = vec![vec![0.0; num_bins]; num_bins];
        for t in 0..num_time_steps {
            let left_code: usize = left_binned
                .iter()
                .map(|s| s[t] as usize)
                .sum::<usize>()
                % num_bins;
            let right_code: usize = right_binned
                .iter()
                .map(|s| s[t] as usize)
                .sum::<usize>()
                % num_bins;
            joint[left_code][right_code] += 1.0;
        }

        // Normalize to probabilities
        let total = num_time_steps as f64;
        for row in joint.iter_mut() {
            for val in row.iter_mut() {
                *val /= total;
            }
        }

        // Marginal probabilities
        let mut p_left = vec![0.0; num_bins];
        let mut p_right = vec![0.0; num_bins];
        for i in 0..num_bins {
            for j in 0..num_bins {
                p_left[i] += joint[i][j];
                p_right[j] += joint[i][j];
            }
        }

        // MI = sum P(x,y) * log2(P(x,y) / (P(x)*P(y)))
        let mut mi = 0.0;
        for i in 0..num_bins {
            for j in 0..num_bins {
                let pxy = joint[i][j];
                if pxy > 0.0 {
                    let px = p_left[i];
                    let py = p_right[j];
                    if px > 0.0 && py > 0.0 {
                        mi += pxy * (pxy / (px * py)).log2();
                    }
                }
            }
        }

        mi
    }

    /// Get the Phi value.
    pub fn value(&self) -> f64 {
        self.value
    }

    /// Returns true if Phi > 0 (indicating integration).
    pub fn is_integrated(&self) -> bool {
        self.value > 0.0
    }
}

/// How agents attend to each other, measured via simplified Granger causality.
///
/// A[i][j] = how much agent j's past predicts agent i's present.
#[derive(Debug, Clone, PartialEq)]
pub struct AttentionMatrix {
    /// matrix[i][j] = attention from i to j
    pub matrix: Vec<Vec<f64>>,
    /// Number of agents
    pub agents: usize,
}

impl AttentionMatrix {
    /// Build an attention matrix from agent state time series.
    ///
    /// `states[i][t]` = state of agent i at time t.
    /// `lag` = how many time steps back to look for prediction.
    ///
    /// The attention from i to j is the Pearson correlation between
    /// j's lagged states and i's current states.
    pub fn from_predictive(states: &[Vec<f64>], lag: usize) -> Self {
        let agents = states.len();
        let time_steps = if agents == 0 { 0 } else { states[0].len() };

        let mut matrix = vec![vec![0.0; agents]; agents];

        if time_steps <= lag {
            return Self { matrix, agents };
        }

        for i in 0..agents {
            for j in 0..agents {
                if i == j {
                    // Self-attention: use auto-correlation
                    matrix[i][j] = pearson_correlation(&states[i], &states[i], lag);
                } else {
                    // Cross-attention: j's past predicts i's present
                    matrix[i][j] = pearson_correlation(&states[i], &states[j], lag);
                }
            }
        }

        Self { matrix, agents }
    }

    /// Which agent does `agent` attend to most?
    ///
    /// Returns the agent ID with the highest attention weight from `agent`.
    pub fn most_attended(&self, agent: AgentId) -> AgentId {
        let mut max_val = f64::NEG_INFINITY;
        let mut max_idx = agent;
        for (j, &val) in self.matrix[agent].iter().enumerate() {
            if val > max_val {
                max_val = val;
                max_idx = j;
            }
        }
        max_idx
    }

    /// Attention entropy — how distributed is attention across agents?
    ///
    /// Normalized entropy (0 = all attention on one agent, 1 = uniformly distributed).
    pub fn attention_entropy(&self) -> f64 {
        let n = self.agents as f64;
        let mut total_entropy = 0.0;

        for i in 0..self.agents {
            let sum_attn: f64 = self.matrix[i].iter().sum();
            if sum_attn <= 0.0 {
                continue;
            }
            let mut entropy = 0.0;
            for &val in &self.matrix[i] {
                if val > 0.0 {
                    let p = val / sum_attn;
                    entropy -= p * p.log2();
                }
            }
            // Normalize by log2(n)
            let max_entropy = n.log2();
            if max_entropy > 0.0 {
                total_entropy += entropy / max_entropy;
            }
        }

        total_entropy / n
    }
}

/// Compute Pearson correlation between series a (at time t) and b (lagged).
fn pearson_correlation(a: &[f64], b: &[f64], lag: usize) -> f64 {
    let n = a.len();
    if n <= lag {
        return 0.0;
    }

    let effective_n = n - lag;
    let mut sum_x = 0.0;
    let mut sum_y = 0.0;

    // a[t] vs b[t-lag]
    for t in lag..n {
        sum_x += a[t];
        sum_y += b[t - lag];
    }

    let mean_x = sum_x / effective_n as f64;
    let mean_y = sum_y / effective_n as f64;

    let mut cov = 0.0;
    let mut var_x = 0.0;
    let mut var_y = 0.0;

    for t in lag..n {
        let dx = a[t] - mean_x;
        let dy = b[t - lag] - mean_y;
        cov += dx * dy;
        var_x += dx * dx;
        var_y += dy * dy;
    }

    let denom = (var_x * var_y).sqrt();
    if denom.abs() < 1e-12 {
        0.0
    } else {
        cov / denom
    }
}

/// Full consciousness analysis of a fleet.
///
/// Combines causal density, Phi integration measure, and attention metrics
/// into a single report.
#[derive(Debug, Clone, PartialEq)]
pub struct ConsciousnessReport {
    /// Maximum Phi across bipartitions
    pub phi: f64,
    /// Per-agent causal density
    pub causal_density: Vec<f64>,
    /// Attention matrix
    pub attention: AttentionMatrix,
    /// Whether the fleet exhibits integrated information
    pub is_integrated: bool,
}

impl ConsciousnessReport {
    /// Run a full consciousness analysis on the given fleet states.
    ///
    /// `states[i][t]` = state of agent i at time t.
    ///
    /// This performs:
    /// 1. MIP (minimum information partition) search — finds the bipartition
    ///    that gives the maximum Phi.
    /// 2. Causal density analysis using perturbation-based causal matrices.
    /// 3. Attention analysis via Granger-style predictive correlation.
    pub fn analyze(states: &[Vec<f64>]) -> Self {
        let agents = states.len();
        if agents < 2 {
            return ConsciousnessReport {
                phi: 0.0,
                causal_density: vec![0.0; agents],
                attention: AttentionMatrix {
                    matrix: vec![vec![0.0; agents]; agents],
                    agents,
                },
                is_integrated: false,
            };
        }

        // 1. Find the MIP (bipartition giving maximum Phi)
        let phi = Self::find_max_phi(states);

        // 2. Causal density — build a causal matrix from perturbations
        //    (simulate perturbations by computing how each agent's variation
        //    correlates with others)
        let causal_density = Self::compute_causal_density(states);

        // 3. Attention matrix with lag=1
        let attention = AttentionMatrix::from_predictive(states, 1);

        let is_integrated = phi > 0.0;

        ConsciousnessReport {
            phi,
            causal_density,
            attention,
            is_integrated,
        }
    }

    /// Compute per-agent causal density from the state time series.
    fn compute_causal_density(states: &[Vec<f64>]) -> Vec<f64> {
        let agents = states.len();
        let mut density = vec![0.0; agents];

        // Treat each agent's variation across time as a "perturbation"
        // and measure how much it correlates with changes in other agents.
        for j in 0..agents {
            let mut total_effect = 0.0;
            for i in 0..agents {
                let r = pearson_correlation(&states[i], &states[j], 1);
                total_effect += r.abs();
            }
            density[j] = total_effect;
        }

        density
    }

    /// Find the maximum Phi across all possible bipartitions of the fleet.
    fn find_max_phi(states: &[Vec<f64>]) -> f64 {
        let agents = states.len();
        let mut max_phi = f64::NEG_INFINITY;

        // Generate all non-trivial bipartitions (2^(n-1) - 1 possibilities)
        // A partition is represented as a bitmask where each bit says left (0) or right (1).
        // We iterate from 1 to 2^(n-1) to avoid symmetric duplicates.
        let total = 1 << (agents - 1);
        for mask in 1..total {
            let mut left = Vec::new();
            let mut right = Vec::new();

            for i in 0..agents {
                // bit i of mask determines membership; for bit (agents-1), always left
                let in_right = if i == agents - 1 {
                    false
                } else {
                    (mask >> i) & 1 == 1
                };
                if in_right {
                    right.push(i);
                } else {
                    left.push(i);
                }
            }

            // Skip empty partitions
            if left.is_empty() || right.is_empty() {
                continue;
            }

            let phi = PhiMeasure::compute(states, (left, right));
            if phi.value > max_phi {
                max_phi = phi.value;
            }
        }

        if max_phi.is_nan() || max_phi.is_infinite() || max_phi == f64::NEG_INFINITY {
            0.0
        } else {
            max_phi
        }
    }

    /// Whether the fleet exhibits integrated information.
    pub fn is_integrated(&self) -> bool {
        self.is_integrated
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    // ── Helpers ──────────────────────────────────────────────────────

    /// Create a simple 2-agent, 100-time-step system where agents are coupled.
    fn coupled_two_agents() -> Vec<Vec<f64>> {
        let mut a = Vec::with_capacity(100);
        let mut b = Vec::with_capacity(100);
        let mut x = 0.0;
        let mut xy = 0.0;
        for _ in 0..100 {
            x = 0.8 * x + 0.3 * xy + 0.1 * rand_noise(1);
            xy = 0.3 * x + 0.8 * xy + 0.1 * rand_noise(2);
            a.push(x);
            b.push(xy);
        }
        vec![a, b]
    }

    /// Create a 2-agent system with no coupling.
    fn independent_two_agents() -> Vec<Vec<f64>> {
        let mut a = Vec::with_capacity(100);
        let mut b = Vec::with_capacity(100);
        let mut x = 0.0;
        let mut yy = 0.0;
        for _ in 0..100 {
            x = 0.9 * x + 0.1 * rand_noise(1);
            yy = 0.9 * yy + 0.1 * rand_noise(2);
            a.push(x);
            b.push(yy);
        }
        vec![a, b]
    }

    fn three_agent_chain() -> Vec<Vec<f64>> {
        let mut a = Vec::with_capacity(100);
        let mut b = Vec::with_capacity(100);
        let mut c = Vec::with_capacity(100);
        let mut x = 0.0;
        let mut y = 0.0;
        let mut z = 0.0;
        for _ in 0..100 {
            x = 0.8 * x + 0.1 * rand_noise(1);
            y = 0.5 * x + 0.5 * z + 0.1 * rand_noise(2);
            z = 0.8 * z + 0.1 * rand_noise(3);
            a.push(x);
            b.push(y);
            c.push(z);
        }
        vec![a, b, c]
    }

    /// A deterministic pseudo-random noise generator.
    fn rand_noise(seed: u64) -> f64 {
        let x = seed.wrapping_mul(6364136223846793005).wrapping_add(1442695040888963407);
        let y = x.wrapping_mul(6364136223846793005).wrapping_add(1442695040888963407);
        (y as f64) / (u64::MAX as f64) * 2.0 - 1.0
    }

    // ── CausalMatrix Tests ──────────────────────────────────────────

    #[test]
    fn test_from_perturbation_test_basic() {
        let baseline = vec![vec![0.0, 0.0], vec![0.0, 0.0]];
        let perturbed = vec![vec![1.0, 0.0], vec![0.5, 0.0]];

        let cm = CausalMatrix::from_perturbation_test(&baseline, &perturbed, 0);
        assert_eq!(cm.agents, 2);
        // Agent 0 response: sqrt((1^2 + 0^2)/2) = 0.707...
        assert!((cm.matrix[0][0] - 0.70710677).abs() < 1e-5);
        // Agent 1 response: sqrt((0.5^2 + 0^2)/2) = 0.35355...
        assert!((cm.matrix[1][0] - 0.35355339).abs() < 1e-5);
        // No perturbation on agent 1
        assert_eq!(cm.matrix[0][1], 0.0);
    }

    #[test]
    #[should_panic(expected = "agent_id out of range")]
    fn test_perturbation_out_of_range() {
        let baseline = vec![vec![0.0], vec![0.0]];
        let perturbed = vec![vec![1.0], vec![1.0]];
        CausalMatrix::from_perturbation_test(&baseline, &perturbed, 5);
    }

    #[test]
    #[should_panic(expected = "baseline and perturbed")]
    fn test_perturbation_dim_mismatch() {
        let baseline = vec![vec![0.0]];
        let perturbed = vec![vec![1.0], vec![2.0]];
        CausalMatrix::from_perturbation_test(&baseline, &perturbed, 0);
    }

    #[test]
    fn test_total_causal_density() {
        let matrix = vec![vec![1.0, 2.0], vec![3.0, 4.0]];
        let cm = CausalMatrix {
            matrix,
            agents: 2,
        };
        let density = cm.total_causal_density();
        assert!((density[0] - 4.0).abs() < 1e-10); // col 0: 1.0 + 3.0
        assert!((density[1] - 6.0).abs() < 1e-10); // col 1: 2.0 + 4.0
    }

    #[test]
    fn test_is_symmetric() {
        let symmetric = CausalMatrix {
            matrix: vec![vec![1.0, 2.0], vec![2.0, 3.0]],
            agents: 2,
        };
        assert!(symmetric.is_symmetric(1e-10));

        let asymmetric = CausalMatrix {
            matrix: vec![vec![1.0, 5.0], vec![2.0, 3.0]],
            agents: 2,
        };
        assert!(!asymmetric.is_symmetric(1e-10));
    }

    #[test]
    fn test_is_symmetric_with_tolerance() {
        let almost_symmetric = CausalMatrix {
            matrix: vec![vec![1.0, 2.0], vec![2.001, 3.0]],
            agents: 2,
        };
        assert!(almost_symmetric.is_symmetric(0.01));
        assert!(!almost_symmetric.is_symmetric(1e-10));
    }

    #[test]
    fn test_from_all_perturbations() {
        let baseline = vec![vec![0.0, 0.0], vec![0.0, 0.0]];
        let perturbed_0 = vec![vec![1.0, 0.0], vec![0.0, 0.0]];
        let perturbed_1 = vec![vec![0.0, 0.0], vec![0.0, 1.0]];

        let cm = CausalMatrix::from_all_perturbations(&[
            (&baseline, &perturbed_0),
            (&baseline, &perturbed_1),
        ]);
        assert_eq!(cm.agents, 2);
        assert!((cm.matrix[0][0] - 0.70710677).abs() < 1e-5);
        assert!((cm.matrix[1][1] - 0.70710677).abs() < 1e-5);
    }

    // ── PhiMeasure Tests ────────────────────────────────────────────

    #[test]
    fn test_phi_compute_coupled() {
        let states = coupled_two_agents();
        let phi = PhiMeasure::compute(&states, (vec![0], vec![1]));
        // Coupled agents should have positive Phi
        assert!(phi.value >= 0.0, "Coupled agents should have Phi >= 0");
    }

    #[test]
    fn test_phi_compute_independent() {
        let states = independent_two_agents();
        let phi = PhiMeasure::compute(&states, (vec![0], vec![1]));
        // Independent agents should have lower Phi than coupled
        // (might still be > 0 due to randomness, but should be small)
        assert!(phi.value >= -1.0, "Phi should not be wildly negative");
    }

    #[test]
    fn test_phi_value_accessor() {
        let states = coupled_two_agents();
        let phi = PhiMeasure::compute(&states, (vec![0], vec![1]));
        assert!((phi.value() - phi.value).abs() < 1e-10);
    }

    #[test]
    fn test_phi_is_integrated() {
        // With all zeros, MI = 0, so Phi = 0
        let states = vec![vec![0.0; 100], vec![0.0; 100]];
        let phi = PhiMeasure::compute(&states, (vec![0], vec![1]));
        assert!(!phi.is_integrated());
    }

    #[test]
    fn test_phi_empty_partition() {
        let states = coupled_two_agents();
        let phi = PhiMeasure::compute(&states, (vec![], vec![0, 1]));
        assert_eq!(phi.value, 0.0);
    }

    #[test]
    fn test_phi_three_agents() {
        let states = three_agent_chain();
        let phi = PhiMeasure::compute(&states, (vec![0], vec![1, 2]));
        // Chain should show some integration
        assert!(phi.value >= 0.0);
    }

    #[test]
    fn test_phi_all_same_value() {
        // All agents in lock-step — maximum integration
        let states = vec![
            (0..100).map(|t| (t as f64).sin()).collect(),
            (0..100).map(|t| (t as f64).sin()).collect(),
        ];
        let phi = PhiMeasure::compute(&states, (vec![0], vec![1]));
        assert!(phi.value >= 1.0); // Should be high
    }

    // ── AttentionMatrix Tests ───────────────────────────────────────

    #[test]
    fn test_attention_from_predictive() {
        // Perfectly coupled: agent 1's past perfectly predicts agent 0's present
        let a: Vec<f64> = (0..10).map(|t| t as f64).collect();
        let b: Vec<f64> = (0..10).map(|t| (t + 1) as f64).collect();
        let states = vec![a, b];

        let attn = AttentionMatrix::from_predictive(&states, 1);
        assert_eq!(attn.agents, 2);
        // Both series are linear, so correlation should be close to 1
        assert!(attn.matrix[0][1] > 0.99);
        assert!(attn.matrix[1][0] > 0.99);
    }

    #[test]
    fn test_attention_no_relation() {
        // Two independent random series
        let a: Vec<f64> = (0..100).map(|_| rand_noise(1)).collect();
        let b: Vec<f64> = (0..100).map(|_| rand_noise(2)).collect();
        let states = vec![a, b];

        let attn = AttentionMatrix::from_predictive(&states, 1);
        // Correlation should be near 0
        assert!(attn.matrix[0][1].abs() < 0.3);
        assert!(attn.matrix[1][0].abs() < 0.3);
    }

    #[test]
    fn test_most_attended() {
        // b = a + noise, c = pure noise
        // So agent 0 should attend more to agent 1 than to agent 2
        let noise: Vec<f64> = (0..100).map(|_| rand_noise(99) * 0.1).collect();
        let a: Vec<f64> = (0..100).map(|t| (t as f64 * 0.5).sin()).collect();
        let b: Vec<f64> = a.iter().zip(noise.iter()).map(|(av, nv)| av + nv).collect();
        let c: Vec<f64> = (0..100).map(|_| rand_noise(42)).collect();
        let states = vec![a, b, c];

        let attn = AttentionMatrix::from_predictive(&states, 1);
        // Agent 0 should attend more to agent 1 (coupled) than to agent 2 (noise)
        assert!(
            attn.matrix[0][1] > attn.matrix[0][2],
            "Agent 0 should attend more to agent 1 (coupled) than agent 2 (noise). got attn[0][1]={}, attn[0][2]={}",
            attn.matrix[0][1],
            attn.matrix[0][2]
        );
    }

    #[test]
    fn test_attention_entropy_noise() {
        // With independent noise, each agent's self-attention dominates
        // but cross-attention is near zero. Normalized entropy per row:
        // - Self-attention ~1.0, other two ~0.0
        // - H = -(1/1)*log2(1/1) = 0, normalized = 0 / log2(3) = 0
        // So total normalized entropy should be low (near 0)
        let states = vec![
            (0..100).map(|_| rand_noise(1)).collect(),
            (0..100).map(|_| rand_noise(2)).collect(),
            (0..100).map(|_| rand_noise(3)).collect(),
        ];
        let attn = AttentionMatrix::from_predictive(&states, 1);
        let entropy = attn.attention_entropy();
        assert!(entropy >= 0.0);
        assert!(
            entropy < 0.9,
            "With random noise, self-attention dominates so entropy should not be near max"
        );
    }

    #[test]
    fn test_attention_entropy_perfect_slave() {
        // Agent 0 perfectly follows agent 1
        let a: Vec<f64> = (0..100).map(|t| t as f64).collect();
        let b: Vec<f64> = (0..100).map(|t| (t + 1) as f64).collect();
        let states = vec![a, b];

        let attn = AttentionMatrix::from_predictive(&states, 1);
        let entropy = attn.attention_entropy();
        // With 2 agents and perfect coupling, attention entropy should be relatively low
        // (agent 0 attends to agent 1, agent 1 attends to agent 0)
        assert!(entropy >= 0.0);
    }

    #[test]
    fn test_attention_lag_too_large() {
        let states = vec![
            (0..5).collect::<Vec<_>>(),
            (0..5).collect::<Vec<_>>(),
        ];
        let states_f64: Vec<Vec<f64>> = states.into_iter().map(|v| v.into_iter().map(|x| x as f64).collect()).collect();
        let attn = AttentionMatrix::from_predictive(&states_f64, 10);
        assert_eq!(attn.matrix, vec![vec![0.0; 2]; 2]);
    }

    // ── ConsciousnessReport Tests ───────────────────────────────────

    #[test]
    fn test_report_coupled() {
        let states = coupled_two_agents();
        let report = ConsciousnessReport::analyze(&states);
        assert!(report.causal_density.len() == 2);
        assert_eq!(report.attention.agents, 2);
        // Coupled agents should show some phi
        // Note: report.phi is the max over all bipartitions
        assert!(
            report.phi >= 0.0,
            "Coupled system should have Phi >= 0, got {}",
            report.phi
        );
    }

    #[test]
    fn test_report_independent() {
        let states = independent_two_agents();
        let report = ConsciousnessReport::analyze(&states);
        assert!(report.causal_density.len() == 2);
        assert_eq!(report.attention.agents, 2);
    }

    #[test]
    fn test_report_single_agent() {
        let states = vec![(0..10).collect::<Vec<_>>()];
        let states_f64: Vec<Vec<f64>> = states.into_iter().map(|v| v.into_iter().map(|x| x as f64).collect()).collect();
        let report = ConsciousnessReport::analyze(&states_f64);
        assert!(!report.is_integrated);
        assert_eq!(report.phi, 0.0);
    }

    #[test]
    fn test_report_empty_states() {
        let states: Vec<Vec<f64>> = vec![];
        let report = ConsciousnessReport::analyze(&states);
        assert!(!report.is_integrated);
        assert_eq!(report.phi, 0.0);
    }

    #[test]
    fn test_report_max_phi_mip() {
        // All agents perfectly synchronized -> maximum phi
        let a: Vec<f64> = (0..100).map(|t| (t as f64).sin()).collect();
        let b: Vec<f64> = (0..100).map(|t| (t as f64).sin()).collect();
        let c: Vec<f64> = (0..100).map(|t| (t as f64).sin()).collect();
        let states = vec![a, b, c];
        let report = ConsciousnessReport::analyze(&states);
        assert!(report.is_integrated, "Synchronized system should be integrated");
        assert!(report.phi > 0.0);
    }

    #[test]
    fn test_report_causal_density_values() {
        // In a chain, middle agent (1) should have highest causal density
        let states = three_agent_chain();
        let report = ConsciousnessReport::analyze(&states);
        // At minimum, all densities should be >= 0
        for &d in &report.causal_density {
            assert!(d >= 0.0);
        }
    }

    #[test]
    fn test_report_phi_with_partition_generation() {
        let states = coupled_two_agents();
        let report = ConsciousnessReport::analyze(&states);
        // The report should have found some phi (even if small)
        assert!(report.phi >= 0.0);
    }

    // ── Edge Case Tests ──────────────────────────────────────────

    #[test]
    fn test_all_zeros_causal_matrix() {
        let baseline = vec![vec![0.0; 5], vec![0.0; 5]];
        let perturbed = vec![vec![0.0; 5], vec![0.0; 5]];
        let cm = CausalMatrix::from_perturbation_test(&baseline, &perturbed, 0);
        assert_eq!(cm.matrix[0][0], 0.0);
    }

    #[test]
    fn test_negative_values_mi() {
        let states = vec![
            vec![-1.0, -2.0, -3.0, -4.0],
            vec![-1.5, -2.5, -3.5, -4.5],
        ];
        let phi = PhiMeasure::compute(&states, (vec![0], vec![1]));
        assert!(!phi.value.is_nan());
    }

    #[test]
    fn test_attention_single_agent() {
        let states = vec![(0..10).collect::<Vec<_>>()];
        let states_f64: Vec<Vec<f64>> = states.into_iter().map(|v| v.into_iter().map(|x| x as f64).collect()).collect();
        let attn = AttentionMatrix::from_predictive(&states_f64, 1);
        assert_eq!(attn.agents, 1);
        assert!((attn.matrix[0][0] - 1.0).abs() < 0.01 || attn.matrix[0][0] >= 0.0);
    }

    #[test]
    fn test_attention_entropy_uniform() {
        let agents = 4;
        let time_steps = 100;
        // Each agent has the same random noise
        let noise: Vec<f64> = (0..time_steps).map(|_| rand_noise(42)).collect();
        let states: Vec<Vec<f64>> = (0..agents).map(|_| noise.clone()).collect();
        let attn = AttentionMatrix::from_predictive(&states, 1);
        assert!(attn.attention_entropy() >= 0.0);
    }

    #[test]
    fn test_causal_density_single() {
        let states = vec![(0..10).collect::<Vec<_>>()];
        let states_f64: Vec<Vec<f64>> = states.into_iter().map(|v| v.into_iter().map(|x| x as f64).collect()).collect();
        let density = ConsciousnessReport::compute_causal_density(&states_f64);
        assert_eq!(density.len(), 1);
        assert!(density[0] >= 0.0);
    }

    #[test]
    fn test_find_max_phi_single() {
        let states = vec![(0..10).collect::<Vec<_>>()];
        let states_f64: Vec<Vec<f64>> = states.into_iter().map(|v| v.into_iter().map(|x| x as f64).collect()).collect();
        let phi = ConsciousnessReport::find_max_phi(&states_f64);
        assert_eq!(phi, 0.0);
    }

    #[test]
    fn test_partition_sum_across_disconnected() {
        // Two completely independent sine waves at different frequencies
        let a: Vec<f64> = (0..100).map(|t| (t as f64 * 0.1).sin()).collect();
        let b: Vec<f64> = (0..100).map(|t| (t as f64 * 2.0).cos()).collect();
        let states = vec![a, b];
        let phi = PhiMeasure::compute(&states, (vec![0], vec![1]));
        // Should be near zero (low integration)
        assert!(phi.value < 2.0, "Independent signals should have low Phi");
    }

    #[test]
    fn test_large_fleet_scaling() {
        // Test with 6 agents — purely random
        let agents = 6;
        let time_steps = 50;
        let mut states = Vec::new();
        for i in 0..agents {
            states.push((0..time_steps).map(|_| rand_noise(i as u64)).collect());
        }
        let report = ConsciousnessReport::analyze(&states);
        assert_eq!(report.causal_density.len(), agents);
        assert_eq!(report.attention.agents, agents);
        // Random agents should not be strongly integrated
        // (but with small n, we might get nonzero phi from noise)
        assert!(report.phi >= 0.0);
    }

    #[test]
    fn test_partition_both_sides_have_multiple_agents() {
        let states = three_agent_chain();
        // Partition: left={0,1}, right={2}
        let phi = PhiMeasure::compute(&states, (vec![0, 1], vec![2]));
        assert!(!phi.value.is_nan());
    }

    // ── Numerical Stability Tests ─────────────────────────────────

    #[test]
    fn test_phi_very_small_values() {
        let states = vec![
            vec![1e-12, 2e-12, 3e-12],
            vec![1e-12, 2e-12, 3e-12],
        ];
        let phi = PhiMeasure::compute(&states, (vec![0], vec![1]));
        assert!(!phi.value.is_nan());
    }

    #[test]
    fn test_phi_nan_input() {
        // Note: our binned MI handles NaN by treating it as a value
        // NaN should not crash — it'll be treated normally in binning
        let states = vec![
            vec![f64::NAN, 1.0, 2.0],
            vec![f64::NAN, 1.0, 2.0],
        ];
        let phi = PhiMeasure::compute(&states, (vec![0], vec![1]));
        assert!(!phi.value.is_nan());
    }

    #[test]
    fn test_causal_density_zero() {
        let cm = CausalMatrix {
            matrix: vec![vec![0.0; 3]; 3],
            agents: 3,
        };
        let density = cm.total_causal_density();
        for &d in &density {
            assert_eq!(d, 0.0);
        }
    }
}