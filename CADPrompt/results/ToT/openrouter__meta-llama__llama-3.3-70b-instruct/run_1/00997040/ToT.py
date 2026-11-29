from cadquery import cq

# Create a new CAD query object
result = cq.Workplane("XY").tag('base')

# Sketch the thin rectangle
result = result.rect(0.75, 0.0018).tag('rectangle')

# Sketch the first square
result = result.moveTo(0.75/2 - 0.021/2, 0.0018).rect(0.021, 0.021).tag('square1')

# Sketch the second square
result = result.moveTo(0.75/2 - 0.0192/2, 0.0018 + 0.021).rect(0.0192, 0.0192).tag('square2')

# Close the shape by drawing lines to connect the squares and the rectangle
result = result.moveTo(0.75, 0.0018 + 0.021).lineTo(0.75, 0).lineTo(0, 0).lineTo(0, 0.0018 + 0.021 + 0.0192).close()

# Extrude the shape to create the 3D object
result = result.extrude(0.84)

# Export the result as an STL file
result.val().exportStl("ToT.stl")