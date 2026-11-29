import cadquery as cq
rect_length = 0.051687
rect_width = 0.120604
trapezium_base = rect_length
trapezium_top = rect_length * 0.5
trapezium_height = rect_width * 0.4
sketch = cq.Workplane("XY")
sketch = sketch.moveTo(0, 0).lineTo(rect_length, 0).lineTo(rect_length, rect_width).lineTo(0, rect_width).close()
trapezium_base_left = 0
trapezium_base_right = rect_length
trapezium_top_left = (rect_length - trapezium_top) / 2
trapezium_top_right = trapezium_top_left + trapezium_top
trapezium_top_y = rect_width + trapezium_height
sketch = sketch.moveTo(trapezium_base_left, rect_width)
sketch = sketch.lineTo(trapezium_base_right, rect_width)
sketch = sketch.lineTo(trapezium_top_right, trapezium_top_y)
sketch = sketch.lineTo(trapezium_top_left, trapezium_top_y)
sketch = sketch.close()
result = sketch.extrude(0.75)
result.val().exportStl("MCTS_with_Const.stl")
