import cadquery as cq
base = 0.95149
height = 0.15482
extrude_depth = 0.11183
half_base = base / 2
triangle_points = [(-half_base, 0), (half_base, 0), (0, height), (-half_base, 0)]
result = cq.Workplane('XY').polyline(triangle_points).close().extrude(extrude_depth)
result.val().exportStl('MCTS_with_Const.stl')