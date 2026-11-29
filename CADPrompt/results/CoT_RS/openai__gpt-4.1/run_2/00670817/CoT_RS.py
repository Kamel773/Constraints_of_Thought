import cadquery as cq

# Step 1: Create a circle with diameter 1.5 units and extrude it by 0.113636 units to make a cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(1.5 / 2)
    .extrude(0.113636)
)

# Step 2: Create a through hole at the center with diameter 0.738636 units
cylinder_with_hole = (
    cylinder
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .hole(0.738636, depth=0.113636)
)

# Export as STL
cylinder_with_hole.val().exportStl("CoT_RS.stl")
