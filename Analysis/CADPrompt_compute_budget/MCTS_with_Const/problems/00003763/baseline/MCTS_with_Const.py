import cadquery as cq
# First cylinder
cyl1_height = 0.248985
cyl1_diameter = 0.192096
cyl1 = cq.Workplane('XY').circle(cyl1_diameter/2).extrude(cyl1_height)
# Second cylinder
cyl2_height = 0.220645
cyl2_diameter = 0.13302
cyl2 = cq.Workplane('XY').circle(cyl2_diameter/2).extrude(cyl2_height)
cyl2 = cyl2.translate((0,0,-cyl2_height))
# Third cylinder
cyl3_height = 0.070261
cyl3_diameter = 0.250707
cyl3 = cq.Workplane('XY').circle(cyl3_diameter/2).extrude(cyl3_height)
cyl3 = cyl3.translate((0,0,-cyl2_height-cyl3_height))
# Combine cylinders
assembly = cyl1.union(cyl2).union(cyl3)
# Through-hole cut
hole_height = cyl1_height + cyl2_height + cyl3_height  # 0.539891
hole_diameter = 0.098666
assembly = assembly.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_diameter, hole_height)
result = assembly
result.val().exportStl("MCTS_with_Const.stl")