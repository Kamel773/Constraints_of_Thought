import cadquery as cq
# Parameters
cyl_diam = 0.249945
cyl_height = 0.75
z_offset = 0.125404
# Create the first cylinder
cyl1 = cq.Workplane("XY").circle(cyl_diam/2).extrude(cyl_height)
# Create the second cylinder and translate along Z
cyl2 = cq.Workplane("XY").circle(cyl_diam/2).extrude(cyl_height).translate((0, 0, z_offset))
# Subtract the second cylinder from the first
crescent = cyl1.cut(cyl2)
# Translate the result by -cyl_height/2 along Y to center
result = crescent.translate((0, -cyl_height/2, 0))
result.val().exportStl("MCTS_with_Const.stl")