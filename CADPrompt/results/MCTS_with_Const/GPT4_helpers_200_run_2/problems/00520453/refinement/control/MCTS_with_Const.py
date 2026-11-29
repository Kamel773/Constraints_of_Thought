import cadquery as cq
base_length = 0.95149
height = 0.15482
extrude_depth = 0.11183
half_base = base_length / 2
triangle_pts = [(-half_base, 0), (half_base, 0), (0, height), (-half_base, 0)]
result = cq.Workplane('XY').polyline(triangle_pts).close().extrude(extrude_depth)
result.val().exportStl("MCTS_with_Const.stl")