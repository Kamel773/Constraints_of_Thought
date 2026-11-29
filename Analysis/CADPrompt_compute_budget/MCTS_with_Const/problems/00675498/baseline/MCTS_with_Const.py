import cadquery as cq
rect_length = 0.75
rect_width = 0.664347
trap_height = 0.374227
trap_base_short = 0.280836
trap_base_long = 0.562673
# Start 2D sketch on XY
sketch = cq.Workplane('XY')
# Draw rectangle (base at (0,0)), longer sides along X
sketch = sketch.moveTo(0, 0).rect(rect_length, rect_width, centered=False)
# Coordinates of rectangle corners (starting from (0,0))
# (0,0): lower-left, (rect_length,0): lower-right
# (rect_length,rect_width): upper-right, (0,rect_width): upper-left
# Attach trapezoid to right side (at x=rect_length)
trap_attach_x = rect_length
trap_attach_y = (rect_width - trap_base_long) / 2
# Trapezoid points (start at lower-left, CCW):
# 1. (trap_attach_x, trap_attach_y)
# 2. (trap_attach_x + trap_height, trap_attach_y)
# 3. (trap_attach_x + trap_height, trap_attach_y + trap_base_short)
# 4. (trap_attach_x, trap_attach_y + trap_base_long)
sketch = sketch.moveTo(trap_attach_x, trap_attach_y)
sketch = sketch.lineTo(trap_attach_x + trap_height, trap_attach_y)
sketch = sketch.lineTo(trap_attach_x + trap_height, trap_attach_y + trap_base_short)
sketch = sketch.lineTo(trap_attach_x, trap_attach_y + trap_base_long)
sketch = sketch.close()
# Extrude the composite profile
result = sketch.extrude(rect_width)
result.val().exportStl("MCTS_with_Const.stl")