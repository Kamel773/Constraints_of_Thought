import cadquery as cq

# Parameters
cylinder_diameter = 0.988192
cylinder_height = 0.75
octagon_diameter = 0.79436
num_sides = 8

# Create the cylinder
result = (
    cq.Workplane("XY")
    .circle(cylinder_diameter / 2)
    .extrude(cylinder_height)
)

# Create the octagonal hole
result = (
    result.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .polygon(num_sides, octagon_diameter / 2)
    .cutBlind(-cylinder_height)
)

# Export as STL
result.val().exportStl("CoT.stl")
