from cadquery import cq

# Create a new CadQuery workplane
workplane = cq.Workplane('XY')

# Draw a sketch of a square with a length and width of0.86802 units
square = workplane.rect(0.86802,0.8682)

# Modify the sketch by attaching a semi-circle with a diameter of 0.86802 units to the top of the square
semi_circle = workplane.move((0, 0.86802)).circle(0.43401).consolidate()

# Combine the square and semi-circle sketches
sketch = square.union(semi_circle)

# Extrude this entire sketch to a height of 0.152284 units to form the 3D object
result = sketch.extrude(0.152284)

# Save the output as an STL file
result.val().exportStl("CoT.stl")