import cadquery as cq

# Step 1: Create the base cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(1.5 / 2)
    .extrude(0.113636)
)

# Step 2: Create the central hole
cylinder_with_hole = (
    cylinder
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .hole(0.738636, depth=0.113636)
)

# Export the result as STL
cylinder_with_hole.val().exportStl("CoT.stl")