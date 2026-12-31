#![forbid(unsafe_code)]
#![warn(missing_docs)]
// Vector kernels index position/velocity/gradient in lockstep.
#![allow(clippy::needless_range_loop)]

//! Gradient flows on agent state spaces with a conservation constraint.
//!
//! Gradient flow `dx/dt = −∇f(x)` is the continuous limit of gradient
//! descent. With the conservation constraint `Σxᵢ = C` — a fixed total
//! budget redistributed among coordinates — each step is followed by
//! the exact Euclidean projection onto the hyperplane `Σxᵢ = C`
//! (subtract the mean error from every coordinate). The line search
//! is a projected Armijo search: it evaluates the *projected* point,
//! so its sufficient-decrease guarantee survives the constraint.
//!
//! ```
//! use si_gradient_flow::{quadratic, quadratic_grad, GradientDescent, OptMethod};
//!
//! // Minimise Σxᵢ² subject to Σxᵢ = 10: optimum is x = (5, 5).
//! let mut gd = GradientDescent::constrained(vec![8.0, 2.0], 0.1, 10.0);
//! let result = gd.optimize(&quadratic_grad, &quadratic, 200, OptMethod::Vanilla);
//! assert!(result.max_constraint_error() < 1e-9);
//! assert!((gd.position[0] - 5.0).abs() < 1e-6);
//! assert!((gd.position[1] - 5.0).abs() < 1e-6);
//! ```

/// Quadratic potential `f(x) = Σxᵢ²`.
pub fn quadratic(x: &[f64]) -> f64 {
    x.iter().map(|xi| xi * xi).sum()
}
/// Gradient of [`quadratic`]: `∇f(x) = 2x`.
pub fn quadratic_grad(x: &[f64]) -> Vec<f64> {
    x.iter().map(|xi| 2.0 * xi).collect()
}

/// Rosenbrock potential `Σ [(1−xᵢ)² + 100(xᵢ₊₁−xᵢ²)²]`, minimum 0 at `(1,…,1)`.
pub fn rosenbrock(x: &[f64]) -> f64 {
    let mut sum = 0.0;
    for i in 0..x.len().saturating_sub(1) {
        sum += (1.0 - x[i]).powi(2) + 100.0 * (x[i + 1] - x[i].powi(2)).powi(2);
    }
    sum
}
/// Gradient of [`rosenbrock`].
pub fn rosenbrock_grad(x: &[f64]) -> Vec<f64> {
    let n = x.len();
    let mut g = vec![0.0; n];
    for i in 0..n.saturating_sub(1) {
        g[i] += -2.0 * (1.0 - x[i]) - 400.0 * x[i] * (x[i + 1] - x[i].powi(2));
        g[i + 1] += 200.0 * (x[i + 1] - x[i].powi(2));
    }
    g
}

/// Rastrigin potential `10n + Σ [xᵢ² − 10cos(2πxᵢ)]`, global minimum 0 at the origin, many local minima.
pub fn rastrigin(x: &[f64]) -> f64 {
    10.0 * x.len() as f64
        + x.iter()
            .map(|xi| xi * xi - 10.0 * (2.0 * std::f64::consts::PI * xi).cos())
            .sum::<f64>()
}
/// Gradient of [`rastrigin`].
pub fn rastrigin_grad(x: &[f64]) -> Vec<f64> {
    x.iter()
        .map(|xi| {
            2.0 * xi + 10.0 * 2.0 * std::f64::consts::PI * (2.0 * std::f64::consts::PI * xi).sin()
        })
        .collect()
}

/// Gradient descent state.
#[derive(Debug, Clone)]
pub struct GradientDescent {
    /// Current point.
    pub position: Vec<f64>,
    /// Momentum velocity, same dimension as `position`.
    pub velocity: Vec<f64>,
    /// Step size (initial step for line search).
    pub learning_rate: f64,
    /// Conservation total `C` in `Σxᵢ = C`, or `None` unconstrained.
    pub constraint_total: Option<f64>,
}

impl GradientDescent {
    /// Unconstrained gradient descent from `position` with step `lr`.
    ///
    /// # Panics
    /// Panics if `position` is empty or non-finite, or `lr` is not
    /// positive and finite.
    pub fn new(position: Vec<f64>, lr: f64) -> Self {
        Self::check(&position, lr);
        let n = position.len();
        Self {
            position,
            velocity: vec![0.0; n],
            learning_rate: lr,
            constraint_total: None,
        }
    }

    /// Gradient descent constrained to `Σxᵢ = total`. The starting
    /// position is projected onto the hyperplane immediately, so the
    /// invariant holds before the first step.
    ///
    /// # Panics
    /// As [`new`](Self::new), and if `total` is not finite.
    pub fn constrained(position: Vec<f64>, lr: f64, total: f64) -> Self {
        Self::check(&position, lr);
        assert!(total.is_finite(), "constraint total must be finite");
        let n = position.len();
        let mut gd = Self {
            position,
            velocity: vec![0.0; n],
            learning_rate: lr,
            constraint_total: Some(total),
        };
        gd.project_onto_constraint();
        gd
    }

    fn check(position: &[f64], lr: f64) {
        assert!(!position.is_empty(), "position must be nonempty");
        assert!(
            position.iter().all(|x| x.is_finite()),
            "position must be finite"
        );
        assert!(
            lr > 0.0 && lr.is_finite(),
            "learning rate must be positive and finite"
        );
    }

    fn checked_grad(&self, grad_fn: &dyn Fn(&[f64]) -> Vec<f64>, at: &[f64]) -> Vec<f64> {
        let g = grad_fn(at);
        assert_eq!(
            g.len(),
            self.position.len(),
            "gradient dimension must match position"
        );
        g
    }

    /// Project position onto the hyperplane `Σxᵢ = C` (exact Euclidean
    /// projection: subtract the mean error from every coordinate) and
    /// project velocity onto its tangent space `Σvᵢ = 0`, so momentum
    /// does not accumulate a component the projection must undo.
    /// No-op when unconstrained.
    pub fn project_onto_constraint(&mut self) {
        if let Some(c) = self.constraint_total {
            let n = self.position.len() as f64;
            let correction = (c - self.position.iter().sum::<f64>()) / n;
            for xi in &mut self.position {
                *xi += correction;
            }
            let mean_v = self.velocity.iter().sum::<f64>() / n;
            for vi in &mut self.velocity {
                *vi -= mean_v;
            }
        }
    }

    /// Project an arbitrary point onto `Σxᵢ = C` (identity when
    /// unconstrained).
    fn projected(&self, mut x: Vec<f64>) -> Vec<f64> {
        if let Some(c) = self.constraint_total {
            let correction = (c - x.iter().sum::<f64>()) / x.len() as f64;
            for xi in &mut x {
                *xi += correction;
            }
        }
        x
    }

    /// One step of vanilla gradient descent.
    pub fn step(&mut self, grad_fn: &dyn Fn(&[f64]) -> Vec<f64>) {
        let g = self.checked_grad(grad_fn, &self.position.clone());
        for i in 0..self.position.len() {
            self.position[i] -= self.learning_rate * g[i];
        }
        self.project_onto_constraint();
    }

    /// One step with momentum (heavy ball method).
    pub fn step_with_momentum(&mut self, grad_fn: &dyn Fn(&[f64]) -> Vec<f64>, momentum: f64) {
        assert!((0.0..1.0).contains(&momentum), "momentum must be in [0, 1)");
        let g = self.checked_grad(grad_fn, &self.position.clone());
        for i in 0..self.position.len() {
            self.velocity[i] = momentum * self.velocity[i] - self.learning_rate * g[i];
            self.position[i] += self.velocity[i];
        }
        self.project_onto_constraint();
    }

    /// One step with Nesterov accelerated gradient.
    pub fn step_nesterov(&mut self, grad_fn: &dyn Fn(&[f64]) -> Vec<f64>, momentum: f64) {
        assert!((0.0..1.0).contains(&momentum), "momentum must be in [0, 1)");
        let n = self.position.len();
        let lookahead: Vec<f64> = self
            .position
            .iter()
            .zip(self.velocity.iter())
            .map(|(xi, vi)| xi + momentum * vi)
            .collect();
        let g = self.checked_grad(grad_fn, &lookahead);
        for i in 0..n {
            self.velocity[i] = momentum * self.velocity[i] - self.learning_rate * g[i];
            self.position[i] += self.velocity[i];
        }
        self.project_onto_constraint();
    }

    /// Backtracking line search with the projected Armijo condition.
    ///
    /// Tries `x(t) = P(x − t∇f(x))` (`P` the constraint projection,
    /// identity when unconstrained) starting from `t = learning_rate`,
    /// halving by `beta` until the sufficient-decrease condition
    /// `f(x(t)) ≤ f(x) − (sigma/t)·‖x(t) − x‖²` holds. Evaluating the
    /// projected point is the point: an Armijo test on the
    /// unprojected point guarantees nothing once projection moves it.
    /// If no step satisfies the condition within 50 halvings the
    /// position is left unchanged rather than taking an untested step.
    ///
    /// # Panics
    /// Panics unless `0 < beta < 1` and `0 < sigma < 1`.
    pub fn line_search_step(
        &mut self,
        grad_fn: &dyn Fn(&[f64]) -> Vec<f64>,
        val_fn: &dyn Fn(&[f64]) -> f64,
        beta: f64,
        sigma: f64,
    ) {
        assert!((0.0..1.0).contains(&beta), "beta must be in (0, 1)");
        assert!((0.0..1.0).contains(&sigma), "sigma must be in (0, 1)");
        let g = self.checked_grad(grad_fn, &self.position.clone());
        let f0 = val_fn(&self.position);
        let mut t = self.learning_rate;
        for _ in 0..50 {
            let raw: Vec<f64> = self
                .position
                .iter()
                .zip(g.iter())
                .map(|(xi, gi)| xi - t * gi)
                .collect();
            let candidate = self.projected(raw);
            let step_sq: f64 = candidate
                .iter()
                .zip(self.position.iter())
                .map(|(a, b)| (a - b).powi(2))
                .sum();
            if step_sq == 0.0 {
                return; // Projected gradient is zero: constrained stationary point.
            }
            if val_fn(&candidate) <= f0 - (sigma / t) * step_sq {
                self.position = candidate;
                self.project_onto_constraint();
                return;
            }
            t *= beta;
        }
        // No acceptable step found: stay put.
    }

    /// Run optimization, return trajectory.
    pub fn optimize(
        &mut self,
        grad_fn: &dyn Fn(&[f64]) -> Vec<f64>,
        val_fn: &dyn Fn(&[f64]) -> f64,
        n_steps: usize,
        method: OptMethod,
    ) -> FlowResult {
        let mut trajectory = vec![self.position.clone()];
        let mut values = vec![val_fn(&self.position)];
        let mut constraint_errors = vec![];
        for _ in 0..n_steps {
            match method {
                OptMethod::Vanilla => self.step(grad_fn),
                OptMethod::Momentum(m) => self.step_with_momentum(grad_fn, m),
                OptMethod::Nesterov(m) => self.step_nesterov(grad_fn, m),
                OptMethod::LineSearch => self.line_search_step(grad_fn, val_fn, 0.5, 0.1),
            }
            trajectory.push(self.position.clone());
            values.push(val_fn(&self.position));
            let err = if let Some(c) = self.constraint_total {
                (self.position.iter().sum::<f64>() - c).abs()
            } else {
                0.0
            };
            constraint_errors.push(err);
        }
        FlowResult {
            trajectory,
            values,
            constraint_errors,
        }
    }
}

/// Optimisation method for [`GradientDescent::optimize`].
#[derive(Debug, Clone)]
pub enum OptMethod {
    /// Plain gradient descent at the fixed learning rate.
    Vanilla,
    /// Heavy-ball momentum with coefficient in `[0, 1)`.
    Momentum(f64),
    /// Nesterov-style lookahead momentum with coefficient in `[0, 1)`.
    Nesterov(f64),
    /// Projected Armijo backtracking line search.
    LineSearch,
}

/// Result of gradient flow optimization.
#[derive(Debug, Clone)]
pub struct FlowResult {
    /// Position before the first step and after each step (`n_steps + 1` points).
    pub trajectory: Vec<Vec<f64>>,
    /// Objective value at each trajectory point.
    pub values: Vec<f64>,
    /// `|Σxᵢ − C|` after each step (0 when unconstrained).
    pub constraint_errors: Vec<f64>,
}

impl FlowResult {
    /// Objective value at the final point (`NaN` for a hand-built empty result).
    pub fn final_value(&self) -> f64 {
        self.values.last().copied().unwrap_or(f64::NAN)
    }
    /// Largest constraint error over the run.
    pub fn max_constraint_error(&self) -> f64 {
        self.constraint_errors
            .iter()
            .cloned()
            .fold(0.0_f64, f64::max)
    }
    /// Whether the last step changed the objective by less than `tol`.
    pub fn converged(&self, tol: f64) -> bool {
        let n = self.values.len();
        if n < 2 {
            return false;
        }
        (self.values[n - 1] - self.values[n - 2]).abs() < tol
    }
}

/// Fleet gradient flow — multiple agents optimizing simultaneously.
#[derive(Debug, Clone)]
pub struct FleetGradientFlow {
    /// The agents, each optimising independently under its own constraint.
    pub agents: Vec<GradientDescent>,
}

impl FleetGradientFlow {
    /// A fleet of independent optimisers.
    pub fn new(agents: Vec<GradientDescent>) -> Self {
        Self { agents }
    }

    /// One vanilla step for every agent.
    pub fn step(&mut self, grad_fn: &dyn Fn(&[f64]) -> Vec<f64>) {
        for agent in &mut self.agents {
            agent.step(grad_fn);
        }
    }

    /// Run vanilla descent for every agent; one result per agent, in order.
    pub fn optimize(
        &mut self,
        grad_fn: &dyn Fn(&[f64]) -> Vec<f64>,
        val_fn: &dyn Fn(&[f64]) -> f64,
        n_steps: usize,
    ) -> Vec<FlowResult> {
        self.agents
            .iter_mut()
            .map(|a| a.optimize(grad_fn, val_fn, n_steps, OptMethod::Vanilla))
            .collect()
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_quadratic_grad() {
        let g = quadratic_grad(&[1.0, 2.0, 3.0]);
        assert!((g[0] - 2.0).abs() < 1e-10);
        assert!((g[1] - 4.0).abs() < 1e-10);
        assert!((g[2] - 6.0).abs() < 1e-10);
    }

    #[test]
    fn test_rosenbrock_minimum() {
        let x = vec![1.0, 1.0];
        assert!(rosenbrock(&x) < 1e-10);
        let g = rosenbrock_grad(&x);
        assert!(g.iter().map(|gi| gi.abs()).sum::<f64>() < 1e-6);
    }

    #[test]
    fn test_rastrigin_minimum() {
        let x = vec![0.0, 0.0];
        assert!(rastrigin(&x) < 1e-10);
    }

    #[test]
    fn test_vanilla_converges_quadratic() {
        let mut gd = GradientDescent::new(vec![3.0, 4.0], 0.1);
        let result = gd.optimize(&quadratic_grad, &quadratic, 200, OptMethod::Vanilla);
        assert!(
            result.final_value() < 0.1,
            "Should converge near 0, got {}",
            result.final_value()
        );
    }

    #[test]
    fn test_constraint_projection() {
        let mut gd = GradientDescent::constrained(vec![3.0, 7.0], 0.1, 10.0);
        gd.position = vec![5.0, 6.0]; // sum = 11, target = 10
        gd.project_onto_constraint();
        let sum: f64 = gd.position.iter().sum();
        assert!((sum - 10.0).abs() < 1e-10, "Sum should be 10, got {}", sum);
    }

    #[test]
    fn test_constrained_optimization() {
        let mut gd = GradientDescent::constrained(vec![8.0, 2.0], 0.01, 10.0);
        let result = gd.optimize(&quadratic_grad, &quadratic, 500, OptMethod::Vanilla);
        assert!(result.max_constraint_error() < 1e-9);
        let sum: f64 = gd.position.iter().sum();
        assert!(
            (sum - 10.0).abs() < 0.1,
            "Constraint should hold: sum={}",
            sum
        );
    }

    #[test]
    fn test_momentum_faster() {
        let mut vanilla = GradientDescent::new(vec![5.0, 5.0], 0.01);
        let mut momentum = GradientDescent::new(vec![5.0, 5.0], 0.01);
        let vr = vanilla.optimize(&quadratic_grad, &quadratic, 50, OptMethod::Vanilla);
        let mr = momentum.optimize(&quadratic_grad, &quadratic, 50, OptMethod::Momentum(0.9));
        assert!(
            mr.final_value() <= vr.final_value() + 0.01,
            "Momentum should be at least as good: {} vs {}",
            mr.final_value(),
            vr.final_value()
        );
    }

    #[test]
    fn test_nesterov_converges() {
        let mut gd = GradientDescent::new(vec![3.0, 4.0], 0.01);
        let result = gd.optimize(&quadratic_grad, &quadratic, 200, OptMethod::Nesterov(0.9));
        assert!(result.final_value() < 1.0);
    }

    #[test]
    fn test_line_search() {
        let mut gd = GradientDescent::new(vec![5.0, 5.0], 1.0);
        let result = gd.optimize(&quadratic_grad, &quadratic, 100, OptMethod::LineSearch);
        assert!(result.final_value() < 1.0);
    }

    #[test]
    fn test_trajectory_length() {
        let mut gd = GradientDescent::new(vec![1.0, 1.0], 0.1);
        let result = gd.optimize(&quadratic_grad, &quadratic, 50, OptMethod::Vanilla);
        assert_eq!(result.trajectory.len(), 51);
        assert_eq!(result.values.len(), 51);
    }

    #[test]
    fn test_rosenbrock_converges() {
        let mut gd = GradientDescent::new(vec![0.0, 0.0], 0.001);
        let result = gd.optimize(&rosenbrock_grad, &rosenbrock, 5000, OptMethod::Vanilla);
        assert!(
            result.final_value() < 5.0,
            "Rosenbrock should improve: {}",
            result.final_value()
        );
    }

    #[test]
    fn test_fleet_gradient_flow() {
        let agents = vec![
            GradientDescent::new(vec![3.0, 4.0], 0.1),
            GradientDescent::new(vec![-2.0, 5.0], 0.1),
        ];
        let mut fleet = FleetGradientFlow::new(agents);
        let results = fleet.optimize(&quadratic_grad, &quadratic, 200);
        assert_eq!(results.len(), 2);
        assert!(results[0].final_value() < 1.0);
        assert!(results[1].final_value() < 1.0);
    }

    #[test]
    fn test_convergence_check() {
        let mut gd = GradientDescent::new(vec![0.01, 0.01], 0.01);
        let result = gd.optimize(&quadratic_grad, &quadratic, 500, OptMethod::Vanilla);
        assert!(result.converged(1e-4));
    }

    #[test]
    fn test_constraint_error_tracking() {
        let mut gd = GradientDescent::constrained(vec![8.0, 2.0], 0.01, 10.0);
        let result = gd.optimize(&quadratic_grad, &quadratic, 200, OptMethod::Vanilla);
        assert!(result.max_constraint_error() < 1.0);
    }

    #[test]
    fn test_grad_descent_lowers_value() {
        let mut gd = GradientDescent::new(vec![5.0], 0.1);
        let result = gd.optimize(&quadratic_grad, &quadratic, 10, OptMethod::Vanilla);
        assert!(result.values.last() < result.values.first());
    }

    #[test]
    fn test_multi_dim() {
        let mut gd = GradientDescent::new(vec![1.0, 2.0, 3.0, 4.0], 0.05);
        let result = gd.optimize(&quadratic_grad, &quadratic, 300, OptMethod::Vanilla);
        assert!(result.final_value() < 0.5);
    }

    #[test]
    fn test_rastrigin_grad_descent() {
        let mut gd = GradientDescent::new(vec![0.5, 0.5], 0.01);
        let result = gd.optimize(&rastrigin_grad, &rastrigin, 500, OptMethod::Vanilla);
        // Rastrigin has many local minima — just verify it doesn't diverge
        assert!(result.final_value().is_finite());
        assert!(result.final_value() < 100.0);
    }

    #[test]
    fn test_constrained_fleet() {
        let agents = vec![
            GradientDescent::constrained(vec![8.0, 2.0], 0.01, 10.0),
            GradientDescent::constrained(vec![1.0, 9.0], 0.01, 10.0),
        ];
        let mut fleet = FleetGradientFlow::new(agents);
        let results = fleet.optimize(&quadratic_grad, &quadratic, 500);
        for r in &results {
            assert!(r.max_constraint_error() < 1.0);
        }
    }

    #[test]
    fn test_constrained_optimum_is_equal_split() {
        // min Σxᵢ² s.t. Σxᵢ = C is xᵢ = C/n (Lagrange / QM-AM).
        let mut gd = GradientDescent::constrained(vec![9.0, 1.0, 2.0], 0.1, 12.0);
        let result = gd.optimize(&quadratic_grad, &quadratic, 300, OptMethod::Vanilla);
        assert!(result.max_constraint_error() < 1e-9);
        for &xi in &gd.position {
            assert!((xi - 4.0).abs() < 1e-6, "x_i = {xi}");
        }
        assert!((result.final_value() - 48.0).abs() < 1e-6);
    }

    #[test]
    fn test_constrained_line_search_descends_monotonically() {
        // Regression: the old Armijo test evaluated the unprojected
        // point, so under a binding constraint steps could ascend.
        let mut gd = GradientDescent::constrained(vec![8.0, 2.0], 10.0, 10.0);
        let result = gd.optimize(&quadratic_grad, &quadratic, 50, OptMethod::LineSearch);
        for w in result.values.windows(2) {
            assert!(w[1] <= w[0] + 1e-12, "ascent: {} -> {}", w[0], w[1]);
        }
        assert!(result.max_constraint_error() < 1e-9);
        assert!((result.final_value() - 50.0).abs() < 1e-6);
    }

    #[test]
    fn test_velocity_projected_to_tangent_space() {
        let mut gd = GradientDescent::constrained(vec![8.0, 2.0], 0.01, 10.0);
        for _ in 0..20 {
            gd.step_with_momentum(&quadratic_grad, 0.9);
            let sum_v: f64 = gd.velocity.iter().sum();
            assert!(sum_v.abs() < 1e-12, "Σv = {sum_v}");
            let sum_x: f64 = gd.position.iter().sum();
            assert!((sum_x - 10.0).abs() < 1e-12);
        }
    }

    #[test]
    fn test_gradient_finite_difference() {
        // Analytic gradients vs central differences for the potentials.
        let x = [0.7, -1.3, 2.1];
        let eps = 1e-6;
        for (f, g) in [
            (
                quadratic as fn(&[f64]) -> f64,
                quadratic_grad as fn(&[f64]) -> Vec<f64>,
            ),
            (rosenbrock, rosenbrock_grad),
            (rastrigin, rastrigin_grad),
        ] {
            let analytic = g(&x);
            for i in 0..x.len() {
                let mut xp = x;
                xp[i] += eps;
                let mut xm = x;
                xm[i] -= eps;
                let numeric = (f(&xp) - f(&xm)) / (2.0 * eps);
                assert!(
                    (analytic[i] - numeric).abs() < 1e-4,
                    "grad[{i}] {} vs {numeric}",
                    analytic[i]
                );
            }
        }
    }
}
