import cadquery as cq

# Step 1: Create a circle sketch with diameter 1.5 units, then extrude
cylinder = (
    cq.Workplane("XY")
    .circle(1.5 / 2)
    .extrude(0.113636)
)

# Step 2: Cut a through hole at the center with diameter 0.738636 units
cylinder_with_hole = (
    cylinder
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .hole(0.738636)
)

# Step 3: Export the resulting solid as STL
cylinder_with_hole.val().exportStl("CoT_RS.stl")