from cadquery import cq

# Create a square sketch with specified side length
side_length = 0.32592
square = cq.Sketch().rect(side_length, side_length)

# Sketch a right-angle triangle with specified edge lengths
edge_length_1 = 0.32592
edge_length_2 = 0.32592
triangle = cq.Sketch().polygon([(0, 0), (edge_length_1, 0), (0, edge_length_2)])

# Align the triangle with the square, sharing one edge
combined_sketch = square.combine(triangle.translate((0, side_length)))

# Combine the square and triangle sketches into a single sketch
sketch = combined_sketch

# Extrude the combined sketch to form the 3D object
extrusion_height = 0.023387
object = sketch.extrude(extrusion_height)

# Export the 3D object as an STL file
result = object.val()
result.exportStl("Const.stl")