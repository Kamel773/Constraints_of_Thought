from cadquery import cq

cq = cq
# Sketching a circle with a diameter of 0.358436 units
base_circle = cq.Workplane("XY").circle(0.358436 / 2).extrude(0.1)
# Sketching a long thin rectangle with specified dimensions
rectangle = cq.Workplane("XY").rect(0.592709, 0.192347).extrude(0.1)
# Positioning the rectangle at the edge of the circle with overlap
combined_sketch = base_circle.union(rectangle.translate((0, -0.358436 / 2 + 0.02193)))
# Creating a small circular hole near the top edge of the rectangle
hole = cq.Workplane("XY").circle(0.052367/ 2).translate((0, 0.192347 - 0.048552)).extrude(0.1)
# Combining all sketches to form a closed area
sketch = combined_sketch.cut(hole)
# Extruding the sketch to a depth of 0.029536 units
thermometer = sketch
# Saving the output as an STL file
result = thermometer.val().exportStl("CoT.stl")