import cadquery as cq

# Dimensions
base_diameter = 1.5
base_height = 0.114796

top_diameter = 1.17857
top_height = 0.306123

# Create the base cylinder
base = cq.Workplane("XY").circle(base_diameter / 2).extrude(base_height)

# Create the top (smaller) cylinder and position it on top of the base

top = (
    cq.Workplane("XY")
    .circle(top_diameter / 2)
    .extrude(top_height)
    .translate((0, 0, base_height))
)

# Combine the two cylinders
result = base.union(top)

# Export as STL
result.val().exportStl("CoT.stl")
