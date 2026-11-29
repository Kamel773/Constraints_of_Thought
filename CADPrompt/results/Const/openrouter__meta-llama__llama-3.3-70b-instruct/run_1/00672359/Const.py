from cadquery import cq

# Define the side length of the square
side_length = 0.32592

# Define the extrusion height
extrusion_height = 0.023387

# Create a square sketch
square_sketch = cq.Sketch()
_square_sketch = square_sketch.rect(side_length, side_length)

# Create a right-angle triangle sketch with shorter edges matching the square's side length
triangle_sketch = cq.Sketch()
_triangle_sketch = (triangle_sketch
    .line((0, 0), (side_length, 0))
    .line((side_length, 0), (side_length, side_length)))

# Attach the triangle to the top of the square, aligning one of the shorter right-angle edges with the square
combined_sketch = _square_sketch.combine(_triangle_sketch.moved(cq.Vector(0, side_length, 0)))

# Extrude the combined sketch by the specified height to form the 3D object
result = cq.Workplane(combined_sketch).extrude(extrusion_height)

# Export the resulting solid object as an STL file
result.val().exportStl("Const.stl")