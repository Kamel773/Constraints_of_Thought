import cadquery as cq
# First cylinder: height=0.248985, diameter=0.192096
cyl1 = cq.Workplane('XY').circle(0.192096/2).extrude(0.248985)
# Second cylinder: height=0.220645, diameter=0.13302, base on top of first cylinder
cyl2 = cq.Workplane('XY').circle(0.13302/2).extrude(0.220645).translate((0, 0, 0.248985))
# Third cylinder: height=0.070261, diameter=0.250707, base on top of second cylinder
cyl3 = cq.Workplane('XY').circle(0.250707/2).extrude(0.070261).translate((0, 0, 0.248985 + 0.220645))
# Combine the three cylinders
model = cyl1.union(cyl2).union(cyl3)
# Through hole: diameter=0.098666, height=0.539891 (total assembly height)
hole = cq.Workplane('XY').circle(0.098666/2).extrude(0.539891)
result = model.cut(hole)
result.val().exportStl("MCTS_with_Const.stl")