from cadquery import cq

# Define the base length and height of the triangle
base_length = 0.150756
height = 1.5

# Calculate the x-coordinate of the third vertex to form an isosceles triangle
x3 = base_length / 2

# Define the vertices of the triangle
vertex1 = (0,0)
vertex2 = (base_length,0)
vertex3 = (x3, height)

# Create a CadQuery sketch
sketch = cq.Sketch()

# Add the triangle to the sketch
sketch.segment(vertex1, vertex2)
sketch.segment(vertex2, vertex3)
sketch.segment(vertex3, vertex1)
sketch.close()

# Define the extrude height
extrude_height = 0.188445

# Extrude the sketch to form a 3D object
result = cq.Workplane().placeSketch(sketch).val()
extruded_result = result.extrude(extrude_height)

# Export the result as an STL file
extruded_result.val().exportStl("Const.stl")