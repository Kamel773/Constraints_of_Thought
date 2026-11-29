import cadquery as cq
# Create centered rectangle and extrude
length = 0.66788
width = 0.75
height = 0.32847
result = cq.Workplane('XY').center(0, 0).rect(length, width).extrude(height)
# Export as STL
result.val().exportStl('MCTS_with_Const.stl')