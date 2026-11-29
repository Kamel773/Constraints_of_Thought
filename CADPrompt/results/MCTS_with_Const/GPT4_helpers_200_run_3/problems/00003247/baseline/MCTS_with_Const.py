import cadquery as cq
result = cq.Workplane("XY").box(0.3, 0.7, 0.3)
if not result.val().isValid():
    raise ValueError("Created solid is not valid.")
result.val().exportStl("MCTS_with_Const.stl")