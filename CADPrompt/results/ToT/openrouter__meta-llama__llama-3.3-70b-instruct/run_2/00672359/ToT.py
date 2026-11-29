from cadquery import cq

cq = cq
# Create a workplane
wp = cq.Workplane("XY")

# Create a square with each side measuring 0.32592 units
square = wp.rect(0.32592, 0.32592)

# Create a right-angle triangle and attach it to the top of the square
triangle = wp.moveTo(0, 0.32592).lineTo(0.32592, 0.32592).lineTo(0.32592, 0)

# Combine the square and triangle into a single sketch
sketch = square.add(triangle)

# Extrude the sketch by 0.023387 units to form the 3D object
result = sketch.extrude(0.023387)

# Save the output as an STL file
result.val().exportStl("ToT.stl")