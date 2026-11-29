import cadquery as cq
cyl1_height = 0.248985
cyl1_diameter = 0.192096
cyl2_height = 0.220645
cyl2_diameter = 0.13302
cyl3_height = 0.070261
cyl3_diameter = 0.250707
hole_height = cyl1_height + cyl2_height + cyl3_height
hole_diameter = 0.098666
# First cylinder at Z=0
cyl1 = cq.Workplane('XY').circle(cyl1_diameter / 2).extrude(cyl1_height)
# Second cylinder attaches to base of first, so starts at Z=-cyl2_height
cyl2 = cq.Workplane('XY').circle(cyl2_diameter / 2).extrude(cyl2_height).translate((0, 0, -cyl2_height))
# Third cylinder attaches to the bottom of the second cylinder, so starts at Z=-(cyl2_height + cyl3_height)
cyl3 = cq.Workplane('XY').circle(cyl3_diameter / 2).extrude(cyl3_height).translate((0, 0, -cyl2_height - cyl3_height))
assembly = cyl1.union(cyl2).union(cyl3)
# Through-hole: extends from bottom of third cylinder (lowest Z) to top of first cylinder (highest Z)
hole = cq.Workplane('XY').circle(hole_diameter / 2).extrude(hole_height).translate((0, 0, -cyl2_height - cyl3_height))
result = assembly.cut(hole)
result.val().exportStl("MCTS_with_Const.stl")
