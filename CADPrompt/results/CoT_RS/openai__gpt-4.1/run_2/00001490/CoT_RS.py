import cadquery as cq

# Parameters
total_height = 0.48649
outer_radius = 0.75
cutout_diameter = 0.243243243243244
cutout_radius = cutout_diameter / 2

# Create the main cylinder
cylinder = cq.Workplane("XY").circle(outer_radius).extrude(total_height)

# Create the central cutout
cutout = cq.Workplane("XY").circle(cutout_radius).extrude(total_height)

# Subtract the cutout from the main cylinder
result = cylinder.cut(cutout)

# Export the result as an STL file
result.val().exportStl("CoT_RS.stl")