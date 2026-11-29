import cadquery as cq

# Parameters
diameter_outer = 1.5
height = 0.381001
diameter_hole = 0.060198

# Step 1: Draw the outer circle and extrude to form the cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(diameter_outer / 2)
    .extrude(height)
)

# Step 2: Draw the inner circle and cut the hole through the cylinder
cylinder_with_hole = (
    cylinder
    .faces(">Z")  # Select the top face
    .workplane(centerOption="CenterOfMass")
    .circle(diameter_hole / 2)
    .cutBlind(-height)
)

# Export to STL
cylinder_with_hole.val().exportStl("CoT_RS.stl")