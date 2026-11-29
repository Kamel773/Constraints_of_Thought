import cadquery as cq

# Parameters
cyl_diameter = 0.249945
cyl_height = 0.75
z_offset = 0.125404

# Step 1: Create the first cylinder
cyl1 = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# Step 2: Create the second cylinder (to subtract), translated along Z
cyl2 = (
    cq.Workplane("XY")
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
    .translate((0, 0, z_offset))
)

# Step 3: Subtract the second cylinder from the first to form a crescent
crescent = cyl1.cut(cyl2)

# Step 4: Translate the shape by half the width in the negative Y direction to center it
y_center_offset = -cyl_height / 2
crescent_centered = crescent.translate((0, y_center_offset, 0))

# Export as STL
crescent_centered.val().exportStl("MCTS.stl")