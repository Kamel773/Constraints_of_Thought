from cadquery import cq

# Create a new CadQuery assembly
assembly = cq

# Sketch a circle with a diameter of 0.358436 units
circle = assembly.Workplane("XY").circle(0.358436 / 2).extrude(0.029536)

# Sketch a long thin rectangle with a length of 0.192347 units, a width of 0.592709 units, and a height that is approximately 7 times its width
rectangle = assembly.Workplane("XY").rect(0.192347, 0.592709).extrude(0.592709 * 7)

# Position the rectangle at the edge of the circle, overlapping by 0.02193 units
rectangle = rectangle.translate((0, 0.358436 / 2 - 0.02193, 0))

# Create a small circular hole with a diameter of 0.052367 units, positioned 0.048552 units from the edge of the rectangle
hole = assembly.Workplane("XY").circle(0.052367 / 2).extrude(0.029536).translate((0, 0.592709 - 0.048552, 0))

# Combine the circle, rectangle, and hole to form the thermometer shape
thermometer = circle.union(rectangle).cut(hole)

# Save the output as an STL file
result = thermometer.val().exportStl("CoT.stl")