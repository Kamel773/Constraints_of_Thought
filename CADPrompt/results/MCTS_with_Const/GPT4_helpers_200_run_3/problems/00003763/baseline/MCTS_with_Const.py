import cadquery as cq
# First cylinder
cyl1_height = 0.248985
cyl1_diameter = 0.192096
cyl1 = cq.Workplane('XY').circle(cyl1_diameter / 2).extrude(cyl1_height)
# Second cylinder, attached to base of first cylinder
cyl2_height = 0.220645
cyl2_diameter = 0.13302
cyl2 = cq.Workplane('XY').circle(cyl2_diameter / 2).extrude(cyl2_height).translate((0, 0, -cyl2_height))
# Third cylinder, attached to other end of second cylinder
cyl3_height = 0.070261
cyl3_diameter = 0.250707
cyl3 = cq.Workplane('XY').circle(cyl3_diameter / 2).extrude(cyl3_height).translate((0, 0, -cyl2_height - cyl3_height))
# Combine all three cylinders
assembly = cyl1.union(cyl2).union(cyl3)
# Create central through-hole cut-out
hole_height = cyl1_height + cyl2_height + cyl3_height  # 0.539891
hole_diameter = 0.098666
hole = cq.Workplane('XY').circle(hole_diameter / 2).extrude(hole_height).translate((0, 0, -cyl2_height - cyl3_height))
result = assembly.cut(hole)
result.val().exportStl("MCTS_with_Const.stl")