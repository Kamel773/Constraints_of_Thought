import cadquery as cq

# Cylinder parameters
cyl_height = 0.681818
cyl_diameter = 0.681818
cyl_radius = cyl_diameter / 2

# Top segment parameters
circle_diameter = 1.5
circle_radius = circle_diameter / 2
segment_height = 0.252273

# Create the main cylinder
result = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# Create the top circle and extrude upward from the top face of the cylinder
result = result.faces("+Z").workplane().circle(circle_radius).extrude(segment_height)

# Export to STL
result.val().exportStl("ToT.stl")