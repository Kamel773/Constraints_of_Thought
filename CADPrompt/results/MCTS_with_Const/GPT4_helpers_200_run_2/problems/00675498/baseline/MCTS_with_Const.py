import cadquery as cq
# Dimensions
rect_length = 0.75
rect_height = 0.664347
trap_height = 0.374227
trap_base_short = 0.280836
trap_base_long = 0.562673
extrude_depth = 0.664347

# Start sketch on XY
sketch = cq.Workplane("XY")

# Draw rectangle (origin at (0,0), lower left)
# Rectangle points: (0,0), (rect_length,0), (rect_length,rect_height), (0,rect_height)
rect_pts = [
    (0, 0),
    (rect_length, 0),
    (rect_length, rect_height),
    (0, rect_height)
]

# Attach trapezoid to right side (x = rect_length, vertical edge)
# Trapezoid's longer base attaches to rectangle's right side
# Longer base is trap_base_long, shorter is trap_base_short, height is trap_height
# Place longer base flush with rectangle's right edge, centered vertically
trap_base_long_y0 = rect_height/2 - trap_base_long/2
trap_base_long_y1 = rect_height/2 + trap_base_long/2
trap_base_short_y0 = rect_height/2 - trap_base_short/2
trap_base_short_y1 = rect_height/2 + trap_base_short/2

# Trapezoid points (starting from rectangle's top-right, clockwise)
# Attach trapezoid so its longer base is flush with rectangle's right edge
trap_pts = [
    (rect_length, trap_base_long_y1),  # top of longer base
    (rect_length + trap_height, trap_base_short_y1),  # top of shorter base
    (rect_length + trap_height, trap_base_short_y0),  # bottom of shorter base
    (rect_length, trap_base_long_y0)   # bottom of longer base
]

# Full outline: rectangle bottom left -> bottom right -> trapezoid top (long base) -> trapezoid far top (short base) -> trapezoid far bottom (short base) -> trapezoid base back to rectangle -> rectangle bottom left
outline = [
    rect_pts[0],  # (0,0)
    rect_pts[1],  # (rect_length,0)
    (rect_length, trap_base_long_y0),
    (rect_length + trap_height, trap_base_short_y0),
    (rect_length + trap_height, trap_base_short_y1),
    (rect_length, trap_base_long_y1),
    rect_pts[2],  # (rect_length, rect_height)
    rect_pts[3]   # (0, rect_height)
]

result = sketch.polyline(outline).close().extrude(extrude_depth)
result.val().exportStl("MCTS_with_Const.stl")