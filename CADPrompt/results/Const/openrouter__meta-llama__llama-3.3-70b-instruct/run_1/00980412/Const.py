# Import the necessary modules
from cadquery import cq

# Define the base length and height of the triangular sketch
base_length = 0.037173
height = 0.759401

# Define the thickness of the extrusion
thickness = 0.015931

# Create a right-angled triangular sketch
triangular_sketch = cq.Sketch()
triangular_sketch.segment((0, 0), (base_length, 0))
triangular_sketch.segment((base_length, 0), (0, height))
triangular_sketch.segment((0, height), (0, 0))

# Close the sketch to form a wire
hollowed_sketch = triangular_sketch.close()

# Extrude the hollowed sketch to form the 3D object
result = cq.Workplane('XY').placeSketch(hollowed_sketch).extrude(thickness)

# Export the result as an STL file
result.val().exportStl("Const.stl")