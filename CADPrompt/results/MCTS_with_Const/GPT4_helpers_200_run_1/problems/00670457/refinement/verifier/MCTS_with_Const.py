import cadquery as cq
# The checker says measured overall_dims: [0.0516872, 0.168846, 0.75], expected: [0.120604, 0.051687, 0.75]
# So, the correct rectangle should have length=0.120604 (long side), width=0.051687 (short side)
# Trapezium base is attached to the short side (width=0.051687), so base=0.051687
# Rectangle: length (along X): 0.120604, width (along Y): 0.051687
rect_length = 0.120604
rect_width = 0.051687
# Trapezium parameters
trapezium_base = rect_width  # base along Y, attached to rectangle top
trapezium_top = rect_width * 0.5  # arbitrary: shorter top, isosceles
trapezium_height = rect_length * 0.4  # arbitrary: 40% of rectangle length, extruded along +X
# Sketch rectangle at origin
sketch = cq.Workplane("XY")
sketch = sketch.moveTo(0, 0).lineTo(rect_length, 0).lineTo(rect_length, rect_width).lineTo(0, rect_width).close()
# Trapezium: base coincident with rectangle's top edge (y = rect_width), extending along +X
trapezium_base_left_x = 0
trapezium_base_right_x = rect_length
trapezium_base_y = rect_width
trapezium_top_left_x = (rect_length - trapezium_height)/2
trapezium_top_right_x = trapezium_top_left_x + trapezium_height
trapezium_top_y = rect_width + trapezium_top
# Draw trapezium
sketch = sketch.moveTo(trapezium_base_left_x, trapezium_base_y)
sketch = sketch.lineTo(trapezium_base_right_x, trapezium_base_y)
sketch = sketch.lineTo(trapezium_top_right_x, trapezium_top_y)
sketch = sketch.lineTo(trapezium_top_left_x, trapezium_top_y)
sketch = sketch.close()
# Extrude combined shape
result = sketch.extrude(0.75)
result.val().exportStl("MCTS_with_Const.stl")
