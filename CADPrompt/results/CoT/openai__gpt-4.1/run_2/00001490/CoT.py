import cadquery as cq

# Parameters
outer_radius = 0.75
height = 0.48649
cutout_diameter = 0.243243243243244
cutout_radius = cutout_diameter / 2

# Create the main cylinder
result = cq.Workplane("XY").circle(outer_radius).extrude(height)

# Cut the central hole
result = result.faces('>Z').workplane(centerOption='CenterOfMass').hole(cutout_diameter)

# Export to STL
result.val().exportStl("CoT.stl")