import cadquery as cq

# Parameters
total_height = 0.48649
outer_radius = 0.75
cutout_diameter = 0.243243243243244
cutout_radius = cutout_diameter / 2

# Create main cylinder
result = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .extrude(total_height)
)

# Cut central hole
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .hole(cutout_diameter, total_height)
)

# Export to STL
result.val().exportStl("ToT.stl")