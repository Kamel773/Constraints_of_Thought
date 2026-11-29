import cadquery as cq

# Step 1: Create the base rectangle (main platform)
base_length = 1.5
base_width = 0.153061
base_height = 0.918367

base = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_height, centered=(True, True, False))
)

# Step 2: Define dimensions for the upper tier (smaller rectangle)
tier_length = 1.43878
tier_width = base_width  # 0.153061, same as base
# The 'height' for the tier's sketch is the size in X and Y, real extrusion is in Z
tier_height = 0.841837  # This appears unused as per the plan - extrusion will use the given value
tier_extrude = 0.229592

# Step 3: Position the smaller rectangle centrally on top of the base and extrude upwards
top_z = base_height  # The Z location of the top face of the base

tier = (
    cq.Workplane("XY")
    .workplane(offset=top_z)  # Move to the top face of the base
    .rect(tier_length, tier_width, centered=True)
    .extrude(tier_extrude)
)

# Step 4: Combine base and tier
result = base.union(tier)

# Export the result as STL
result.val().exportStl("Const.stl")