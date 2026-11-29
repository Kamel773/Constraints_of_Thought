import cadquery as cq
base_length = 0.95149
height = 0.15482
extrude_depth = 0.11183
half_base = base_length / 2.0
triangle_points = [(-half_base, 0), (half_base, 0), (0, height)]
result = cq.Workplane('XY').polyline(triangle_points + [triangle_points[0]]).close().extrude(extrude_depth)
result.val().exportStl('MCTS_with_CoT.stl')