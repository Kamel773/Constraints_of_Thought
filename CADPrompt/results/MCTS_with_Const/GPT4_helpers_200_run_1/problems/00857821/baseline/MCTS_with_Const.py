import cadquery as cq

diameter = 0.374906
height = 0.1875

# Circle parameters
circle_cx = diameter / 2  # 0.187453
circle_cy = diameter * 2 - 0.187124  # 0.749812 - 0.187124 = 0.562688
circle_r = diameter / 2  # 0.187453

# Polygon points
poly_p0 = (0, 0)
poly_p1 = (0, diameter)  # (0, 0.374906)
poly_p2 = ((diameter * 0.7) + 0.01883 - 0.0001, diameter)
# Compute: diameter*0.7 = 0.2624342; +0.01883 = 0.2812642; -0.0001 = 0.2811642
poly_p2 = (0.2811642, diameter)  # (0.2811642, 0.374906)

# Start the 2D sketch
sketch = (
    cq.Workplane("XY")
    .moveTo(*poly_p0)
    .lineTo(*poly_p1)
    .lineTo(*poly_p2)
    .close()
    .moveTo(circle_cx, circle_cy)
    .circle(circle_r)
)

# Extrude
result = sketch.extrude(height)

# Center vertically (along Z)
result = result.translate((0, 0, -height/2))

result.val().exportStl("MCTS_with_Const.stl")