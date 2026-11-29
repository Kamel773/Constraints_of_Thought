import cadquery as cq

# Parameters
outer_radius = 0.75
height = 0.48649
cutout_diameter = 0.243243243243244
cutout_radius = cutout_diameter / 2

# Create the main cylinder
cylinder = cq.Workplane("XY").circle(outer_radius).extrude(height)

# Create and cut the central hole
result = cylinder.faces("<Z").workplane().hole(cutout_diameter, height)

# Export to STL
result.val().exportStl("CoT_RS.stl")
