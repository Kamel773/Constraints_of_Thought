import cadquery as cq

# Base rectangle
base_length = 1.5
base_width = 0.153061
base_height = 0.918367

# Top tier rectangle
second_length = 1.43878
second_width = 0.841837
second_height = 0.229592

# Create the base
result = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_height)
)

# Create and add the second tier, centered on the base
top_tier = (
    cq.Workplane("XY")
    .workplane(offset=base_height/2)
    .rect(second_length, second_width)
    .extrude(second_height)
)

# Combine both tiers
final = result.union(top_tier)

# Export as STL
final.val().exportStl("ToT.stl")