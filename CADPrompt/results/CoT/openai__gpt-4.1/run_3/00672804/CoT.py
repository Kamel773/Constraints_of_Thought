import cadquery as cq

# Step 1: Create a square base
base = (
    cq.Workplane("XY")
    .rect(1.5, 1.5)
    .extrude(0.1125)
)

# Step 2: Add a small hole at the center
result = (
    base.faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .hole(0.15)
)

# Export the result as an STL file
result.val().exportStl("CoT.stl")