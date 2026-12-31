-- luau-conservation: Conservation law checking for Roblox games
-- Teaches Noether's theorem: every symmetry has a conserved quantity

local Conservation = {}
Conservation.__index = Conservation

-- Check if a flow is conserved (incoming ≈ outgoing within tolerance)
function Conservation.flowConserved(incoming: {number}, outgoing: {number}, tolerance: number): boolean
    local inSum = 0
    for _, v in ipairs(incoming) do inSum = inSum + v end
    local outSum = 0
    for _, v in ipairs(outgoing) do outSum = outSum + v end
    if inSum == 0 then return outSum <= tolerance end
    return math.abs(inSum - outSum) <= tolerance * math.abs(inSum)
end

-- Check energy conservation across a transform chain
-- transforms: {from: number, to: number, efficiency: number}
function Conservation.energyConserved(inputs: {number}, outputs: {number}, transforms: {any}): {conserved: boolean, ratio: number}
    local inputEnergy = 0
    for _, v in ipairs(inputs) do inputEnergy = inputEnergy + v end
    local outputEnergy = 0
    for _, v in ipairs(outputs) do outputEnergy = outputEnergy + v end
    
    -- Account for transform losses
    local totalEfficiency = 1.0
    for _, t in ipairs(transforms) do
        totalEfficiency = totalEfficiency * (t.efficiency or 1.0)
    end
    
    local expectedOutput = inputEnergy * totalEfficiency
    local ratio = 0
    if expectedOutput > 0 then
        ratio = outputEnergy / expectedOutput
    end
    
    return {
        conserved = math.abs(ratio - 1.0) <= 0.05, -- 5% tolerance
        ratio = ratio,
        inputEnergy = inputEnergy,
        outputEnergy = outputEnergy,
        expectedOutput = expectedOutput,
        efficiency = totalEfficiency,
    }
end

-- Check mass conservation (particles in = particles out)
function Conservation.massConserved(created: number, destroyed: number, tolerance: number): boolean
    return math.abs(created - destroyed) <= tolerance
end

-- Tile flow conservation for PLATO-style monitoring
-- Check if tile values sum to the same total across transforms
function Conservation.tileFlowConserved(before: {number}, after: {number}, tolerance: number): boolean
    local sumBefore = 0
    for _, v in ipairs(before) do sumBefore = sumBefore + v end
    local sumAfter = 0
    for _, v in ipairs(after) do sumAfter = sumAfter + v end
    if sumBefore == 0 then return sumAfter <= tolerance end
    return math.abs(sumBefore - sumAfter) <= tolerance * math.abs(sumBefore)
end

-- Noether symmetry check
-- Given a symmetry operation, verify the corresponding quantity is conserved
function Conservation.noetherCheck(
    symmetryName: string,
    quantityBefore: number,
    quantityAfter: number,
    tolerance: number
): {conserved: boolean, symmetry: string, quantity: string, delta: number}
    local delta = math.abs(quantityBefore - quantityAfter)
    return {
        conserved = delta <= tolerance,
        symmetry = symmetryName,
        quantity = Conservation.symmetryToQuantity(symmetryName),
        delta = delta,
    }
end

-- Map symmetries to conserved quantities (Noether's theorem)
function Conservation.symmetryToQuantity(symmetryName: string): string
    local map = {
        ["time-translation"] = "energy",
        ["space-translation"] = "momentum",
        ["rotation"] = "angular-momentum",
        ["phase"] = "charge",
        ["scale"] = "scaling-dimension",
    }
    return map[symmetryName] or "unknown"
end

-- Verify conservation across multiple steps
-- Returns the step where conservation first breaks (or nil if always conserved)
function Conservation.findViolation(steps: {{before: number, after: number}}, tolerance: number): number?
    for i, step in ipairs(steps) do
        local sumBefore = 0
        for _, v in ipairs(step.before) do sumBefore = sumBefore + v end
        local sumAfter = 0
        for _, v in ipairs(step.after) do sumAfter = sumAfter + v end
        if sumBefore ~= 0 and math.abs(sumBefore - sumAfter) > tolerance * math.abs(sumBefore) then
            return i
        end
    end
    return nil
end

return Conservation
