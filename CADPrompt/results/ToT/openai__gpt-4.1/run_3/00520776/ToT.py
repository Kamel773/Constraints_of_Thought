import cadquery as cq

# Define parameters
cylinder_height = 0.381001
cylinder_diameter = 1.5
hole_diameter = 0.060198

# Create the main cylinder
result = (
    cq.Workplane("XY")
    .circle(cylinder_diameter / 2)
    .extrude(cylinder_height)
)

# Cut the vertical hole through the center
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .circle(hole_diameter / 2)
    .cutBlind(-cylinder_height)
)

# Export the result as STL
result.val().exportStl("ToT.stl")