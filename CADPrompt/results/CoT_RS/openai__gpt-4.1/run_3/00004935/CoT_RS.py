import cadquery as cq

# Dimensions
base_diameter = 1.5
base_height = 0.114796
top_diameter = 1.17857
top_height = 0.306123

# Create the base cylinder
base_cylinder = cq.Workplane("XY").circle(base_diameter / 2).extrude(base_height)

# Create the top (smaller) cylinder
# Start by making it at the origin, then translate up
smaller_cylinder = (
    cq.Workplane("XY")
    .circle(top_diameter / 2)
    .extrude(top_height)
    .translate((0, 0, base_height))  # Move on top of the base cylinder
)

# Combine both cylinders
result = base_cylinder.union(smaller_cylinder)

# Export as STL
result.val().exportStl("CoT_RS.stl")
