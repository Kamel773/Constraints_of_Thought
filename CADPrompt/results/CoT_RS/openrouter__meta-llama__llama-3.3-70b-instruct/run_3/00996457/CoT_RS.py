from cadquery import cq

# Create a sketch of two overlapping circles
sketch = cq.Sketch()

# Draw the larger circles
sketch.circle(0.489821).center(0.130154, 0)
sketch.circle(0.489821).center(-0.130154, 0)

# Draw the smaller circles for cutouts
sketch.circle(0.319623).center(0.130154, 0)
sketch.circle(0.319623).center(-0.130154, 0)

# Create the 2D shape from the sketch
shape2d = sketch.push().faces().wires().toPending().extrude(0.00688)

# Create the 3D object by extruding the 2D shape and export it as STL file
result = shape2d.val().exportStl("CoT_RS.stl")