import cadquery as cq
rect_length = 0.75
rect_height = 0.664347
trap_height = 0.374227
trap_base_short = 0.280836
trap_base_long = 0.562673
extrude_depth = 0.664347
sketch = cq.Workplane("XY")
rect_pts = [
    (0, 0),
    (rect_length, 0),
    (rect_length, rect_height),
    (0, rect_height)
]
trap_base_long_y0 = rect_height / 2 - trap_base_long / 2
trap_base_long_y1 = rect_height / 2 + trap_base_long / 2
trap_base_short_y0 = rect_height / 2 - trap_base_short / 2
trap_base_short_y1 = rect_height / 2 + trap_base_short / 2
outline = [
    (0, 0),
    (rect_length, 0),
    (rect_length, trap_base_long_y0),
    (rect_length + trap_height, trap_base_short_y0),
    (rect_length + trap_height, trap_base_short_y1),
    (rect_length, trap_base_long_y1),
    (rect_length, rect_height),
    (0, rect_height)
]
result = sketch.polyline(outline).close().extrude(extrude_depth)
result.val().exportStl("MCTS_with_Const.stl")
