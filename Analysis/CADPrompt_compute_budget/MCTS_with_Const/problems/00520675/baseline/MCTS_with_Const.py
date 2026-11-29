import cadquery as cq
# Create a cylinder with diameter 1.5 units and height 0.6 units
cyl = cq.Workplane('XY').circle(1.5 / 2).extrude(0.6)
# Shell the top face inward by 0.075 units
cyl = cyl.faces('>Z').shell(-0.075)
# Translate so base is centered at origin (move down by half height)
result = cyl.translate((0, 0, -0.6 / 2))
result.val().exportStl("MCTS_with_Const.stl")