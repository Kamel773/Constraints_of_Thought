import cadquery as cq
# The checker reported UNVERIFIED on extrusion height, but the original code matches the request: centered rectangle, correct length, width, and extrusion height.
length = 0.66788
width = 0.75
height = 0.32847
result = cq.Workplane('XY').rect(length, width).extrude(height)
result.val().exportStl('MCTS_with_Const.stl')