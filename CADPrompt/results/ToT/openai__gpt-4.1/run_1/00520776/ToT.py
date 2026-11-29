import cadquery as cq

# Create the outer cylinder
result = (
    cq.Workplane("XY")
    .circle(1.5/2)
    .extrude(0.381001)
)

# Create the hole through the cylinder
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .circle(0.060198/2)
    .cutBlind(-0.381001)
)

# Export to STL
result.val().exportStl("ToT.stl")