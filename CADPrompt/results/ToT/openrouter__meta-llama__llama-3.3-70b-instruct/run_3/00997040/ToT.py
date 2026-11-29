from cadquery import cq

# Create a new CAD query object
result = cq.Workplane("XY").tag("base")

# Sketch the thin rectangle
result = result.rect(0.75, 0.0018).tag("rectangle")

# Sketch the first square
result = result.moveTo(0.375, 0.0018).rect(0.021, 0.021).tag("square1")

# Sketch the second square
result = result.moveTo(0.375 + 0.021, 0.0018 + 0.021).rect(0.0192, 0.0192).tag("square2")

# Extrude the sketch to create the 3D object
result = result.extrude(0.84)

# Export the result to an STL file
result.val().exportStl("ToT.stl")