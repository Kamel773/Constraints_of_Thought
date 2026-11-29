from cadquery import cq

cq = cq
# Create a workplane to sketch on
workplane = cq.Workplane("XY")

# Sketch a square
square = workplane.rect(0.32592, 0.32592)

# Sketch a right-angle triangle and attach it to the top of the square
triangle = workplane.rect(0.32592, 0.32592).translate((0, 0.32592)).polygon(3, 0.32592)

# Combine the square and triangle sketches
sketch = square.add(triangle)

# Extrude the sketch by 0.023387 units to form the 3D object
result = sketch.extrude(0.023387)

# Save the output as an STL file
result.val().exportStl("ToT.stl")