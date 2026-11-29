import cadquery as cq
base_length = 0.150756
height = 1.5
extrude_height = 0.188445
half_base = base_length / 2
# Vertices: bottom left, bottom right, top
pts = [(-half_base, 0), (half_base, 0), (0, height)]
result = cq.Workplane("XY").polyline(pts).close().extrude(extrude_height)
result.val().exportStl("MCTS_with_Const.stl")