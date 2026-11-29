from cadquery import cq

# Create a new CadQuery assembly
thermometer = cq.Workplane('XY')

# Sketch a circle with a diameter of 0.358436 units
circle = thermometer.circle(0.358436 / 2).extrude(0.029536)

# Sketch a long thin rectangle with a length of 0.192347units, a width of 0.592709 units, and a height that is approximately 7 times its width
rectangle = cq.Workplane('XY').rect(0.192347, 0.592709).extrude(0.592709 * 7)

# Position the rectangle at the edge of the circle, overlapping by0.02193 units
rectangle = rectangle.translate((0, -0.358436 / 2+ 0.02193, 0))

# Create a small circular hole with a diameter of 0.052367 units, positioned 0.048552units from the edge of the rectangle
hole = cq.Workplane('XY').circle(0.052367/ 2).extrude(0.592709 * 7).translate((0, 0.592709 - 0.048552, 0))

# Combine the circle, rectangle, and hole into a single sketch
sketch = circle.union(rectangle).cut(hole)

# Save the 3D object to an STL file
sketch.val().exportStl("CoT_RS.stl")