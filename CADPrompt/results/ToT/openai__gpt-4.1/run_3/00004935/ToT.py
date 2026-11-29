import cadquery as cq

# Base cylinder parameters
base_diameter = 1.5
base_height = 0.114796

# Top cylinder parameters
top_diameter = 1.17857
top_height = 0.306123

doc = cq.Workplane("XY")

# Create base cylinder
base = doc.circle(base_diameter / 2).extrude(base_height)

# Create top cylinder and move it on top of the base cylinder
top = (
    cq.Workplane("XY")
    .circle(top_diameter / 2)
    .extrude(top_height)
    .translate((0, 0, base_height))
)

# Combine the two cylinders
result = base.union(top)

# Export to STL
result.val().exportStl("ToT.stl")