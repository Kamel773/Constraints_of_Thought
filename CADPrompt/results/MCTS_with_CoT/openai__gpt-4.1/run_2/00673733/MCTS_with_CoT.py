import cadquery as cq
# Parameters
cyl_dia = 0.249945
cyl_height = 0.75
z_offset = 0.125404
# Step 1: Base cylinder
cyl1 = cq.Workplane('XY').cylinder(cyl_height, cyl_dia/2)
# Step 2: Second cylinder, translated along Z
cyl2 = cq.Workplane('XY').cylinder(cyl_height, cyl_dia/2).translate((0, 0, z_offset))
# Step 3: Subtract to create crescent
crescent = cyl1.cut(cyl2)
# Center the shape along Y by translating by -cyl_height/2 in Y
crescent_centered = crescent.translate((0, -cyl_height/2, 0))
crescent_centered.val().exportStl("MCTS_with_CoT.stl")