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

# Step 2: Draw the smaller inner circle at the center and cut the hole through the cylinder
cylinder_with_hole = (
    cylinder
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .circle(diameter_hole / 2)
    .extrude(-height)
)

# Export to STL
cylinder_with_hole.val().exportStl("CoT_RS.stl")