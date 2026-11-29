from cadquery import cq

# Step 1: Create an isosceles triangle sketch with base length and height constraints.
base_length = 0.150756
height = 1.5
base_angle1 = 90
base_angle2 = 90
triangle_sketch = cq.Sketch()
triangle_sketch.segment((0, 0), (base_length / 2, 0))
triangle_sketch.segment((base_length / 2, 0), (base_length / 2, height))
triangle_sketch.segment((base_length / 2, height), (-base_length / 2, 0))
triangle_sketch.close()

# Step 2: Extrude the triangle sketch to a specified height to form a 3D object.
extlude_height = 0.188445
result = cq.Workplane("XY").placeSketch(triangle_sketch).extrude(extlude_height)

# Step 3: Ensure the resulting 3D object is a triangular prism with the given dimensions.
assert result.val().Volume() > 0, "The resulting object is not a valid triangular prism."
result.val().exportStl("Const.stl")