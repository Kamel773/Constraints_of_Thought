import cadquery as cq

# Dimensions
cyl_diameter = 0.249945
cyl_height = 0.75
z_offset = 0.125404

# Step 1: Create the base cylinder
cyl1 = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# Step 2: Create the second cylinder, shifted along Z
cyl2 = (
    cq.Workplane("XY")
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
    .translate((0, 0, z_offset))
)

# Step 3: Subtract the second cylinder from the first to get the crescent
crescent = cyl1.cut(cyl2)

# Center the crescent shape by translating it -height/2 in Y (as per spec)
crescent = crescent.translate((0, -cyl_height / 2, 0))

# Export to STL
crescent.val().exportStl("MCTS.stl")