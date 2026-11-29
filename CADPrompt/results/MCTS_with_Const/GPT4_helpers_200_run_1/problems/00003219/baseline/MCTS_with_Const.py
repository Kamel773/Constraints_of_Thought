import cadquery as cq
radius = 0.27226
height = 1.23718
result = cq.Workplane("XY").circle(radius).extrude(height)
result.val().exportStl("MCTS_with_Const.stl")