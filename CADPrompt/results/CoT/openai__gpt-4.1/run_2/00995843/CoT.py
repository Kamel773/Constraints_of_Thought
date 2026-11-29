import cadquery as cq

# Step 1: Create the base cylinder
result = (
    cq.Workplane("XY")
    .circle(0.567213 / 2)
    .extrude(0.5625)
)

# Step 2: Create the smaller top cylinder
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .circle(0.266022 / 2)
    .extrude(0.1875)
)

# Export as STL
result.val().exportStl("CoT.stl")