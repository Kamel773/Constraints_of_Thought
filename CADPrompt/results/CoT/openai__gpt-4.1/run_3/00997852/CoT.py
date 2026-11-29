import cadquery as cq

# Base rectangle dimensions
base_length = 1.5
base_width = 0.153061
base_height = 0.918367

# Upper tier rectangle dimensions
upper_length = 1.43878
upper_width = 0.841837
upper_height = 0.229592

# Create the base rectangular solid
base = cq.Workplane("XY").box(base_length, base_width, base_height)

# Calculate the elevation for the upper tier (top face of the base)
base_top_z = base_height / 2

# Create the upper tier, centered, and placed atop the base
upper = (
    cq.Workplane("XY")
    .workplane(offset=base_top_z)
    .rect(upper_length, upper_width)
    .extrude(upper_height)
)

# Combine the two solids
result = base.union(upper)

# Export to STL
result.val().exportStl("CoT.stl")