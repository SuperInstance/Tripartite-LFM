local Conservation = require(script.Parent:FindFirstChild("luau-conservation") or script.Parent.Parent.src)

local passed = 0
local failed = 0
local function assert(condition, message)
    if condition then passed = passed + 1
    else failed = failed + 1; warn("FAIL: " .. (message or ""))
    end
end

-- Test 1: Flow conserved (equal)
assert(Conservation.flowConserved({1,2,3}, {1,2,3}, 0.01), "equal flow")

-- Test 2: Flow conserved (within tolerance)
assert(Conservation.flowConserved({1,2,3}, {1.01,2,3}, 0.05), "within tolerance")

-- Test 3: Flow violated
assert(not Conservation.flowConserved({1,2,3}, {10,2,3}, 0.05), "flow violated")

-- Test 4: Energy conserved (100% efficiency)
local e1 = Conservation.energyConserved({100}, {100}, {})
assert(e1.conserved, "energy conserved 100%")

-- Test 5: Energy with transforms
local e2 = Conservation.energyConserved({100}, {90}, {{efficiency=0.9}})
assert(e2.conserved, "energy with 90% efficiency")

-- Test 6: Energy violated
local e3 = Conservation.energyConserved({100}, {50}, {{efficiency=0.9}})
assert(not e3.conserved, "energy violated")

-- Test 7: Mass conserved
assert(Conservation.massConserved(100, 100, 1), "mass conserved")
assert(not Conservation.massConserved(100, 90, 1), "mass not conserved")

-- Test 8: Tile flow conserved
assert(Conservation.tileFlowConserved({1,2,3,4}, {1,2,3,4}, 0.01), "tile flow equal")
assert(not Conservation.tileFlowConserved({1,2,3,4}, {10,2,3,4}, 0.01), "tile flow violated")

-- Test 9: Noether check - time translation = energy conservation
local n1 = Conservation.noetherCheck("time-translation", 100, 100.001, 0.01)
assert(n1.conserved, "Noether time conserved")
assert(n1.quantity == "energy", "time→energy")

-- Test 10: Noether - rotation = angular momentum
local n2 = Conservation.noetherCheck("rotation", 5.0, 5.0, 0.01)
assert(n2.quantity == "angular-momentum", "rotation→angular-momentum")

-- Test 11: Noether violation
local n3 = Conservation.noetherCheck("space-translation", 10, 15, 0.01)
assert(not n3.conserved, "Noether violated")

-- Test 12: Symmetry mapping
assert(Conservation.symmetryToQuantity("time-translation") == "energy", "symmetry map energy")
assert(Conservation.symmetryToQuantity("rotation") == "angular-momentum", "symmetry map momentum")
assert(Conservation.symmetryToQuantity("unknown") == "unknown", "symmetry map unknown")

-- Test 13: Find violation (none)
local steps1 = {
    {before={1,2,3}, after={1,2,3}},
    {before={4,5,6}, after={4,5,6}},
}
assert(Conservation.findViolation(steps1, 0.01) == nil, "no violation")

-- Test 14: Find violation (at step 2)
local steps2 = {
    {before={1,2,3}, after={1,2,3}},
    {before={1,2,3}, after={10,2,3}},
}
assert(Conservation.findViolation(steps2, 0.05) == 2, "violation at step 2")

-- Test 15: Empty inputs
assert(Conservation.flowConserved({}, {}, 0.01), "empty flow")

-- Test 16: Single element
assert(Conservation.flowConserved({5}, {5}, 0.01), "single element")

print(string.format("=== luau-conservation: %d passed, %d failed ===", passed, failed))
