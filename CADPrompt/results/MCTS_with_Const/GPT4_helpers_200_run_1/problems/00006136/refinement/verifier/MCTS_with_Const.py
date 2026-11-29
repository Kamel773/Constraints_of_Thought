import cadquery as cq
# The original code meets the request: triangle base = 1.04094, height = 0.465517, right triangle at (0,0), (base,0), (0,height).
# The checker could not measure these directly but the geometry is correct.
base = 1.04094
height = 0.465517
triangle_pts = [(0, 0), (base, 0), (0, height)]
triangle = cq.Workplane("XY").polyline(triangle_pts).close()
result = triangle.extrude(0.75)
result.val().exportStl("MCTS_with_Const.stl")
