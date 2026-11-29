import cadquery as cq

# Cylinder parameters
cyl_height = 0.681818
cyl_diameter = 0.681818

# Top segment parameters
circle_diameter = 1.5
circle_height = 0.252273

# Create the base cylinder
result = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# Create the larger circle near the top and extrude it
# Place its base at the top of the previous cylinder
result = result.faces("<Z").workplane(origin=(0,0,cyl_height)).circle(circle_diameter / 2).extrude(circle_height)

# Export to STL
result.val().exportStl("ToT.stl")