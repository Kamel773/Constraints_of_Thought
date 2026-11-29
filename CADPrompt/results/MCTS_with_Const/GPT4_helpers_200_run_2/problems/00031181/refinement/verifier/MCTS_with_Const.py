import cadquery as cq
# The checker reports UNVERIFIED for centering, but the original code already centers the box at the origin
# because centered=(True, True, True) is used. No change is needed here.
length = 0.61135
width = 0.36026
height = 0.33843
result = cq.Workplane("XY").box(length, width, height, centered=(True, True, True))
result.val().exportStl("MCTS_with_Const.stl")
