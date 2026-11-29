import cadquery as cq

# Step 1: Create a square base
result = (
    cq.Workplane("XY")
    .rect(1.5, 1.5)
    .extrude(0.1125)
)

# Step 2: Add a small center hole
top_face_center = (0, 0)
result = (
    result.faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .hole(0.15)
)

# Export as STL
result.val().exportStl("CoT.stl")
