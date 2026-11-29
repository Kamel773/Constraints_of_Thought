import cadquery as cq

# Parameters
cyl_diameter = 0.249945
cyl_height = 0.75
z_offset = 0.125404
center_offset_y = -cyl_height / 2

# Step 1: Create the base cylinder
cyl1 = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# Step 2: Create the second cylinder, offset along Z
cyl2 = (
    cq.Workplane("XY")
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
    .translate((0, 0, z_offset))
)

# Step 3: Subtract the second cylinder from the first to form a crescent
crescent = cyl1.cut(cyl2)

# Center the crescent by translating it by -half the width along Y
crescent = crescent.translate((0, center_offset_y, 0))

# Export as STL
crescent.val().exportStl("MCTS.stl")