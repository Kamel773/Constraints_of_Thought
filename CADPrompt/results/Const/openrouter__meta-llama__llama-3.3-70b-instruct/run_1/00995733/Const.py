from cadquery import cq

# Step 1: Create a horizontal sketch segment for the L-shaped object
horizontal_length = 0.024896
horizontal_sketch = cq.Sketch()
horizontal_sketch.segment((0, 0), (horizontal_length, 0))

# Step 2: Create a vertical sketch segment with a spline curve for the L-shaped object
curve_length = 0.752339
curve_control_points = [(horizontal_length, 0), (horizontal_length + curve_length / 2, curve_length / 4), (horizontal_length + curve_length, curve_length)]
vertical_sketch = cq.Sketch()
vertical_sketch.spline(curve_control_points)

# Step 3: Extend the vertical sketch segment with a straight line
remaining_length = curve_length
straight_line_start = curve_control_points[-1]
straight_line_end = (straight_line_start[0], straight_line_start[1] + remaining_length)
vertical_sketch.segment(straight_line_start, straight_line_end)

# Step 4: Combine the sketches and extrude the L-shaped sketch to create a 3D object
extrude_depth = 0.018672
L_shape = horizontal_sketch.add(vertical_sketch)
result = (cq.Workplane('XY').placeSketch(L_shape)).extrude(extrude_depth)
result.val().exportStl("Const.stl")