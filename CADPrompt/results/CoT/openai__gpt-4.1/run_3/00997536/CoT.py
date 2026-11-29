import cadquery as cq

# Dimensions
cylinder_diameter = 0.988192
cylinder_height = 0.75
octagon_diameter = 0.79436
num_sides = 8

# Create the main cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(cylinder_diameter / 2)
    .extrude(cylinder_height)
)

# Create the octagonal hole
result = (
    cylinder
    .faces('>Z')  # Select the top face
    .workplane()
    .polygon(num_sides, octagon_diameter)
    .cutBlind(-cylinder_height)
)

# Export the result as STL
result.val().exportStl("CoT.stl")