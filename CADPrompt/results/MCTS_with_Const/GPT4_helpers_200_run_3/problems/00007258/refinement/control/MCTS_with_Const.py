import cadquery as cq
# The original code already centers the box at the origin with centered=(True, True, True)
result = cq.Workplane("XY").box(0.19091, 0.01705, 0.75, centered=(True, True, True))
result.val().exportStl("MCTS_with_Const.stl")