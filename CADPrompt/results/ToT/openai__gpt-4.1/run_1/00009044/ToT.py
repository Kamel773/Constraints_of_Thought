import cadquery as cq

# Main cylinder parameters
cyl_height = 0.375
cyl_diameter = 1.5
cyl_radius = cyl_diameter / 2.0

# Cutout parameters
cutout_diameter = 0.237219
cutout_radius = cutout_diameter / 2.0

# Create the main cylinder
result = (
    cq.Workplane("XY")
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Cut the central hole
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .hole(cutout_diameter)
)

# Export as STL
result.val().exportStl("ToT.stl")