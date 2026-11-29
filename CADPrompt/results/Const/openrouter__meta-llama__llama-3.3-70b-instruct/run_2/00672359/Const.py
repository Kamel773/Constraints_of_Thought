from cadquery import cq

# Define the side length of the square
side_length = 0.32592

# Define the extrusion height
extrusion_height = 0.023387

# Create a square sketch as the base of the irregular rhombus
square = cq.Workplane("XY").rect(side_length, side_length).extrude(extrusion_height)

# Sketch a right-angle triangle to attach to the top of the square
triangle = cq.Workplane("XY").moveTo(side_length, 0).lineTo(0, side_length).lineTo(0, 0).close().extrude(extrusion_height)

# Combine the square and triangle sketches
combined_sketch = square.union(triangle)

# Export the result as an STL file
combined_sketch.val().exportStl("Const.stl")