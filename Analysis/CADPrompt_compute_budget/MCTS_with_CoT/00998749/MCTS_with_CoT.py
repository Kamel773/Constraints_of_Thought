import cadquery as cq
base_width = 0.440093
base_height = 0.143395
base_depth = 0.143395
wall_outer_w = base_width
wall_outer_h = base_height
wall_inner_w = 0.382387
wall_inner_h = 0.0721321
wall_height = 0.131228
inner_corner_radius = 0.017381
tx = wall_inner_h / 2 - 0.030417
ty = wall_inner_w / 2 - 0.030417 + 0.001564
tz = (base_depth + wall_height) / 2
result = (
    cq.Workplane("XY")
    .rect(base_width, base_height)
    .extrude(base_depth)
)
wall_sketch = (
    cq.Sketch()
    .rect(wall_outer_w, wall_outer_h)
    .rect(wall_inner_w, wall_inner_h, mode='s')
)
result = (
    result
    .faces("+Z")
    .workplane()
    .placeSketch(wall_sketch)
    .extrude(wall_height)
)
def inner_edge_selector(edge):
    bb = edge.BoundingBox()
    x_max = bb.xmax
    x_min = bb.xmin
    y_max = bb.ymax
    y_min = bb.ymin
    close_to_xmax = abs(x_max - wall_inner_w/2) < 1e-4
    close_to_xmin = abs(x_min + wall_inner_w/2) < 1e-4
    close_to_ymax = abs(y_max - wall_inner_h/2) < 1e-4
    close_to_ymin = abs(y_min + wall_inner_h/2) < 1e-4
    return (close_to_xmax or close_to_xmin or close_to_ymax or close_to_ymin) and edge.isVertical()
# Use .filter() method on the edges selector
inner_edges = result.edges().filter(inner_edge_selector)
result = inner_edges.fillet(inner_corner_radius)
result = result.translate((tx, ty, tz))
result.val().exportStl("MCTS_with_CoT.stl")