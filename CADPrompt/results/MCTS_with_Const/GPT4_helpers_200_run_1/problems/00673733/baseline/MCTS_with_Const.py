import cadquery as cq
# Parameters
height = 0.75
cyl_dia = 0.249945
cyl_shift = 0.125404
# First cylinder (base)
cyl1 = cq.Workplane('XY').circle(cyl_dia/2).extrude(height)
# Second cylinder (to subtract, shifted in Z)
cyl2 = cq.Workplane('XY').circle(cyl_dia/2).extrude(height).translate((0, 0, cyl_shift))
# Crescent by subtracting the shifted cylinder from the base
crescent = cyl1.cut(cyl2)
# Center the crescent by shifting -0.375 in Y (half the height)
result = crescent.translate((0, -height/2, 0))
result.val().exportStl("MCTS_with_Const.stl")