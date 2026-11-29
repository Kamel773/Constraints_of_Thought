import cadquery as cq
# Parameters
cyl_diameter = 0.249945
cyl_height = 0.75
z_offset = 0.125404
# Create the base cylinder
base_cyl = cq.Workplane('XY').circle(cyl_diameter/2).extrude(cyl_height)
# Create the offset cylinder
offset_cyl = cq.Workplane('XY').circle(cyl_diameter/2).extrude(cyl_height).translate((0, 0, z_offset))
# Subtract to make a crescent
crescent = base_cyl.cut(offset_cyl)
# Center the shape in Y by translating by -cyl_height/2 in Y
result = crescent.translate((0, -cyl_height/2, 0))
result.val().exportStl("MCTS_with_Const.stl")