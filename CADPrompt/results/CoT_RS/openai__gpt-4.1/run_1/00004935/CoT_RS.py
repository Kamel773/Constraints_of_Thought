import cadquery as cq

# Dimensions
base_diameter = 1.5
base_height = 0.114796
top_diameter = 1.17857
top_height = 0.306123

# Create the base cylinder
base_cylinder = cq.Workplane("XY").circle(base_diameter / 2).extrude(base_height)

# Create the top cylinder and position it above the base
# The top cylinder is translated vertically by base_height

top_cylinder = (
    cq.Workplane("XY")
    .circle(top_diameter / 2)
    .extrude(top_height)
    .translate((0, 0, base_height))
)

# Combine the two cylinders
combined = base_cylinder.union(top_cylinder)

# Export as STL
combined.val().exportStl("CoT_RS.stl")
