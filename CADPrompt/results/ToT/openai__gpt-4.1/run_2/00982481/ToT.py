import cadquery as cq

# Cylinder parameters
cyl_height = 0.681818
cyl_diameter = 0.681818
cyl_radius = cyl_diameter / 2

# Upper cylinder (cap) parameters
cap_diameter = 1.5
cap_radius = cap_diameter / 2
cap_height = 0.252273

# Create base cylinder
result = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# Move to the top of the cylinder, create larger circle, and extrude
result = result.faces(">Z").workplane().circle(cap_radius).extrude(cap_height)

# Export to STL
result.val().exportStl("ToT.stl")