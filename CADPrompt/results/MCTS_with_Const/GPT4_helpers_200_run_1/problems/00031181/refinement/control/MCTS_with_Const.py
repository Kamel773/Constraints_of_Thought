import cadquery as cq
length = 0.61135
width = 0.36026
height = 0.33843
result = cq.Workplane("XY").box(length, width, height, centered=(True, True, True))
center = result.val().BoundingBox().center
if not all(abs(c) < 1e-9 for c in center):
    raise ValueError("Prism is not centered at the origin: Center = {}".format(center))
if not result.val().isValid():
    raise ValueError("The solid is not a valid shape.")
result.val().exportStl("MCTS_with_Const.stl")