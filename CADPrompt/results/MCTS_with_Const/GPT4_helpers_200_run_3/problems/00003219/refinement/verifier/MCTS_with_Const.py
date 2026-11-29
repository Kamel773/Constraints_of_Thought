import cadquery as cq
height = 1.23718
radius = 0.27226
result = cq.Workplane("XY").circle(radius).extrude(height)
if not result.val().isValid():
    raise ValueError("Generated solid is not valid.")
result.val().exportStl("MCTS_with_Const.stl")