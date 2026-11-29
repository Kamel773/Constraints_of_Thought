import cadquery as cq

# Base rectangle
base_length = 1.5
base_width = 0.153061
base_height = 0.918367

# Second tier dimensions
second_length = 1.43878
second_width = base_width  # same width as base
second_height = 0.841837
second_extrude = 0.229592

# Create the base
base = cq.Workplane("XY").box(base_length, base_width, base_height)

# Create the second tier, starting on top of the base
second_tier = (
    cq.Workplane("XY")
    .workplane(offset=base_height/2)  # move to top face of base
    .center(0, 0)
    .rect(second_length, second_width)
    .extrude(second_extrude)
)

# Combine the two tiers
result = base.union(second_tier)

# Export as STL
result.val().exportStl("CoT.stl")
