import cadquery as cq
side = 0.32592
extrude_height = 0.023387
# Define square base
pts = [
    (0, 0),
    (side, 0),
    (side, side),
    (0, side)
]
# Define triangle vertices (attached to top of square)
tri_pts = [
    (0, side),
    (side, side),
    (0, side + side)
]
wp = cq.Workplane('XY').polyline(pts).close()
wp = wp.polyline(tri_pts).close()
result = wp.extrude(extrude_height)
result.val().exportStl("MCTS_with_CoT.stl")