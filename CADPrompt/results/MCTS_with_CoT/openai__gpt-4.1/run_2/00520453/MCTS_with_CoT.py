import cadquery as cq
base = 0.95149
height = 0.15482
extrude_depth = 0.11183
half_base = base / 2
points = [(-half_base, 0), (half_base, 0), (0, height)]
result = cq.Workplane('XY').polyline(points + [points[0]]).close().extrude(extrude_depth)
result.val().exportStl("MCTS_with_CoT.stl")