# si-gradient-flow

Gradient flows on agent state spaces with a conservation constraint
`Σxᵢ = C`: projected gradient descent, heavy-ball momentum, Nesterov
lookahead, and a projected Armijo line search, in pure Rust with
zero dependencies.

## Why it exists

An agent fleet with a fixed total budget — compute, attention,
energy — redistributes rather than creates: the state lives on the
hyperplane `Σxᵢ = C`, and every improvement for one coordinate is
paid for by the others. Gradient descent that ignores the constraint
and renormalises afterwards is not the same algorithm: the step, the
momentum, and the line search all interact with the projection.
This crate makes the projection exact and first-class, so the
invariant `Σxᵢ = C` holds to floating-point rounding after every
step, by construction, and is reported per step in the result.
For unconstrained large-scale optimisation use a general solver
(`argmin`, L-BFGS bindings); for inequality constraints (budgets
that must also stay nonnegative) this hyperplane projection is
necessary but not sufficient — see Limitations.

## Theory

**Projection.** The Euclidean projection onto `Σxᵢ = C` subtracts
the mean error from every coordinate:
`P(x)ᵢ = xᵢ + (C − Σxⱼ)/n`. It is exact in one step (no iteration),
and the velocity is projected onto the tangent space `Σvᵢ = 0` at
the same time, so momentum cannot accumulate a normal component
that the next projection must undo. Tests pin both invariants to
`1e-12` over momentum runs. The constrained constructor projects
the starting point immediately, so the invariant holds before the
first step, not just after it.

**Methods.** Vanilla: `x ← P(x − η∇f(x))`. Heavy ball:
`v ← βv − η∇f(x)`, `x ← P(x + v)`. Nesterov-style: gradient
evaluated at the lookahead point `x + βv`. Line search: backtracking
on the *projected* point `x(t) = P(x − t∇f(x))` with the sufficient
decrease condition `f(x(t)) ≤ f(x) − (σ/t)·‖x(t) − x‖²`. Evaluating
the projected point is essential — an Armijo test on the
unprojected point guarantees nothing once projection moves it, and
a regression test pins monotone descent under a binding constraint
with an oversized initial step. If no step satisfies the condition
in 50 halvings, the position is left unchanged rather than taking
an untested step; a zero projected step means a constrained
stationary point.

**What is proved, what is not.** For the quadratic `f(x) = Σxᵢ²`
the constrained minimum is the equal split `xᵢ = C/n` with value
`C²/n` (Lagrange multipliers, or QM–AM); a test pins convergence to
it from `(9, 1, 2)` at `C = 12`. Unconstrained vanilla descent on
the same quadratic contracts by `|1 − 2η|` per step, so it converges
exactly when `0 < η < 1`. Beyond quadratics the guarantees are the
standard ones and no more: the line search descends monotonically
for any smooth `f`; fixed-step methods can diverge if `η` is too
large for the local curvature; momentum is *not* always faster than
vanilla — on the worked example below it is slightly worse after
100 steps — and no claim of that form is made. Analytic gradients
of the three bundled potentials (quadratic, Rosenbrock, Rastrigin)
are checked against central finite differences in the test suite.

## Worked example

```rust
use si_gradient_flow::{quadratic, quadratic_grad, GradientDescent, OptMethod};

// Minimise Σxᵢ² subject to Σxᵢ = 10: optimum is x = (5, 5).
let mut gd = GradientDescent::constrained(vec![8.0, 2.0], 0.1, 10.0);
let result = gd.optimize(&quadratic_grad, &quadratic, 200, OptMethod::Vanilla);
assert!(result.max_constraint_error() < 1e-9);
assert!((gd.position[0] - 5.0).abs() < 1e-6);
```

`cargo run --example basic` prints (measured 2026-12-27):

```text
Vanilla: x = [5.0000, 5.0000], f = 50.0000, max constraint error = 0.00e0
Momentum(0.9): x = [4.9914, 5.0086], f = 50.0001, max constraint error = 0.00e0
LineSearch: x = [5.0000, 5.0000], f = 50.0000, max constraint error = 0.00e0
```

Hand check: `C = 10`, `n = 2`, optimum `(5, 5)`, `f = 50 = C²/n`.

## API guide

Install:

```toml
[dependencies]
si-gradient-flow = "0.1"
```

- `GradientDescent::new(position, lr)` /
  `::constrained(position, lr, total)` — panic on empty/non-finite
  position, nonpositive learning rate, or non-finite total.
- `step`, `step_with_momentum(β)`, `step_nesterov(β)` with
  `β ∈ [0, 1)`, `line_search_step(grad, val, beta, sigma)` with
  `beta, sigma ∈ (0, 1)`. Gradient closures must return a vector of
  the position's dimension; a mismatch panics at the step.
- `optimize(grad, val, n_steps, method) -> FlowResult` — trajectory
  (`n_steps + 1` points including the start), values, and per-step
  constraint errors. `FlowResult::{final_value,
  max_constraint_error, converged(tol)}`.
- `OptMethod::{Vanilla, Momentum(β), Nesterov(β), LineSearch}`.
- Potentials `quadratic`, `rosenbrock`, `rastrigin`, each with its
  analytic gradient (`*_grad`).
- `FleetGradientFlow` — several independent optimisers stepped
  together, one `FlowResult` each. Agents do not interact; coupling
  belongs in the objective the caller supplies.

## Limitations

Equality constraint only: coordinates may go negative, so a budget
that must stay nonnegative needs a simplex projection this crate
does not provide. First-order methods only — no Hessian, no
quasi-Newton. Fixed-step convergence depends on the caller's `η`
relative to local curvature; the line search is the safe default
when curvature is unknown. `converged(tol)` compares the last two
objective values only; it is a stopping heuristic, not a
stationarity certificate.

## Interconnections

One instrument in the SuperInstance `si-*` family of mathematical
lenses on agent fleets (curvature, variational allocation,
conservation diffusion, sheaf gossip — see
`synergy-brainstorming/ESTATE-BEGINNINGS.md` for the combination
argument), and a sibling of
[constraint-dynamics](https://crates.io/crates/constraint-dynamics)
and [conservation-core](https://crates.io/crates/conservation-core):
the conservation total `C` here is the same conserved quantity
those crates audit.

## References

- Bertsekas, D. P. (1999). *Nonlinear Programming*, 2nd ed., §2.3.
  Athena Scientific. (Projected gradient, Armijo rule along the
  projection arc.)
- Polyak, B. T. (1964). Some methods of speeding up the convergence
  of iteration methods. *USSR Computational Mathematics* 4(5).
  (Heavy ball.)
- Nesterov, Y. (1983). A method for solving the convex programming
  problem with convergence rate O(1/k²). *Soviet Mathematics
  Doklady* 27(2).

## Not this? Look next

- Need unconstrained large-scale optimisation? Use a general solver (argmin, L-BFGS). This crate's whole point is the hyperplane Σxᵢ=C: projection is exact and first-class, invariant reported per step.
- Need inequality constraints (nonnegative budgets)? Hyperplane projection is necessary but not sufficient — not implemented; do not renormalise-and-hope, that is a different algorithm.
- Need to *audit* a conserved total rather than optimise under it? Use [conservation-core](https://github.com/SuperInstance/conservation-core) (`Ledger`/`Law`); here C is a constraint on the flow, not a ledger.

## Goes with

Recipe: fleet budget allocation → `FleetGradientFlow`/`GradientDescent::constrained` redistributes under Σxᵢ=C → audit the result with [conservation-core](https://github.com/SuperInstance/conservation-core) `Law` (γ+H=C) → gate reallocation events through [deadband-primitive](https://github.com/SuperInstance/deadband-primitive) so small moves emit nothing. Methods: vanilla projected, heavy-ball, Nesterov lookahead, projected Armijo line search; velocity is projected to Σvᵢ=0 so momentum cannot fight the constraint.

## Help improve / expand

- Simplex projection (Σxᵢ=C and xᵢ≥0) as a separate, named method: done when invariants hold to 1e-12 over momentum runs, as the hyperplane tests do.
- Convergence-rate measurements on the bundled objectives (quadratic/Rosenbrock/Rastrigin): publish command, device, date — no unmeasured rate claims.
- A run where Σxᵢ drifts from C beyond rounding falsifies the invariant — submit x₀, η, method.

## License

MIT
