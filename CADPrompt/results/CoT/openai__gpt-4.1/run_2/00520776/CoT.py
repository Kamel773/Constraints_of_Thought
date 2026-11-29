import cadquery as cq

# Step 1: Draw the outer circle and positively extrude to form the cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(1.5 / 2)
    .extrude(0.381001)
)

# Step 2: Draw the inner circle at the center and negatively extrude to make the hole
cylinder_with_hole = (
    cylinder
    .faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(0.060198 / 2)
    .cutBlind(-0.381001)
)

# Export the result as an STL file
cylinder_with_hole.val().exportStl("CoT.stl")