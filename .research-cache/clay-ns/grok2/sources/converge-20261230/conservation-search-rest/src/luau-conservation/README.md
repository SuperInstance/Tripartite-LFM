# luau-conservation

> Conservation laws for Roblox games. Every symmetry has a conserved quantity — Noether's theorem, playable.

## What This Does

Conservation law checking for Roblox games. Verify that energy, mass, momentum, and tile values are conserved across game transforms. Built for educational games teaching physics and mathematics through gameplay.

The core idea comes from **Noether's theorem**: for every symmetry in a system, there's a corresponding quantity that never changes. Time symmetry → energy conservation. Rotational symmetry → angular momentum. This crate makes that playable.

## Install

### Wally
```toml
[dependencies]
Conservation = "superinstance/luau-conservation@0.1.0"
```

### Manual
Copy `src/` into ReplicatedStorage.

## Quick Start

```lua
local Conservation = require(path.to["luau-conservation"])

-- Check if a crafting recipe conserves mass
local conserved = Conservation.massConserved(
    itemsCreated,   -- number of items created
    itemsDestroyed, -- number consumed
    1               -- tolerance
)

-- Check energy conservation across transforms
local result = Conservation.energyConserved(
    {100},    -- input energies
    {90},     -- output energies
    {{efficiency = 0.9}}  -- transform chain
)
print(string.format("Conserved: %s, Ratio: %.2f", result.conserved, result.ratio))

-- Noether's theorem: check that time symmetry = energy conservation
local noether = Conservation.noetherCheck(
    "time-translation",
    energyBefore,
    energyAfter,
    0.01
)
print(string.format("Symmetry: %s → %s (conserved: %s)",
    noether.symmetry, noether.quantity, noether.conserved))
```

## API Reference

| Function | Description |
|----------|-------------|
| `flowConserved(in, out, tol)` | Check flow conservation |
| `energyConserved(in, out, transforms)` | Check energy with efficiency |
| `massConserved(created, destroyed, tol)` | Check mass balance |
| `tileFlowConserved(before, after, tol)` | Check tile value preservation |
| `noetherCheck(symmetry, before, after, tol)` | Noether's theorem check |
| `symmetryToQuantity(symmetry)` | Map symmetry → conserved quantity |
| `findViolation(steps, tol)` | Find first step breaking conservation |

## Noether's Theorem Mapping

| Symmetry | Conserved Quantity |
|----------|-------------------|
| Time translation | Energy |
| Space translation | Momentum |
| Rotation | Angular momentum |
| Phase | Charge |
| Scale | Scaling dimension |

## License

MIT
