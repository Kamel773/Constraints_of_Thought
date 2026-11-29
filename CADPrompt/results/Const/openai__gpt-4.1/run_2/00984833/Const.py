import cadquery as cq

# Define dimensions
length = 0.475652
width_lower = 0.049547
width_upper = 0.198188
extrude_height = 0.317101

# Step 1 & 2: Create the lower tier (base)
lower_tier = (
    cq.Workplane("XY")
    .rect(length, width_lower)
    .extrude(extrude_height)
)

# Step 3 & 4: Create the upper tier, centered, and stack on top of the lower tier
# Since both are centered at origin, we just need to move the upper rectangle up by extrude_height
upper_tier = (
    cq.Workplane("XY")
    .rect(length, width_upper)
    .extrude(extrude_height)
    .translate((0, 0, extrude_height))
)

# Combine the two tiers
result = lower_tier.union(upper_tier)

# Export the result as STL
result.val().exportStl("Const.stl")