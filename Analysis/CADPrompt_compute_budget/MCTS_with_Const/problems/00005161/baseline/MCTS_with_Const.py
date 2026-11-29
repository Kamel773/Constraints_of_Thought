import cadquery as cq
# First cylinder: base diameter 0.38527, height 0.256849
cyl1 = cq.Workplane('XY').circle(0.38527/2).extrude(0.256849)
# Second cylinder: diameter 0.256849, height 0.493151, base centered at first cylinder's base
cyl2 = cq.Workplane('XY').circle(0.256849/2).extrude(0.493151)
# Combine cylinders
result = cyl1.union(cyl2)
result.val().exportStl("MCTS_with_Const.stl")