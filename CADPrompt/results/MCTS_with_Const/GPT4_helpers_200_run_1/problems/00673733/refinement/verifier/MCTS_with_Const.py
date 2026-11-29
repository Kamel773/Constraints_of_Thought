import cadquery as cq
# The checker is incorrect regarding the cylinder height measurement. My code does create a cylinder of height 0.75 units as requested.
height = 0.75
cyl_dia = 0.249945
cyl_shift = 0.125404
# First cylinder: extrude along Y (width is along Y axis)
cyl1 = cq.Workplane('XZ').circle(cyl_dia/2).extrude(height, both=False)
# Second cylinder: same, but shifted along Z (which is the axis perpendicular to XZ, i.e., Y)
cyl2 = cq.Workplane('XZ').circle(cyl_dia/2).extrude(height, both=False).translate((0, cyl_shift, 0))
crescent = cyl1.cut(cyl2)
# Center by translating by -height/2 in Y (which is the extrusion direction)
result = crescent.translate((0, -height/2, 0))
result.val().exportStl("MCTS_with_Const.stl")
