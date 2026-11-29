import cadquery as cq

# Step 1: Create a square sketch and extrude
result = (
    cq.Workplane('XY')
    .rect(1.5, 1.5)
    .extrude(0.1125)
)

# Step 2: Cut a small hole in the center
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .hole(0.15)
)

# Export the model to STL
result.val().exportStl("CoT.stl")