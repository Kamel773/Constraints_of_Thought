import cadquery as cq
length = 0.59437
width = 0.44577
height = 0.37148
result = cq.Workplane("XY").rect(length, width).extrude(height)
result.val().exportStl("MCTS_with_CoT.stl")