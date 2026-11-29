from cadquery import cq

# Step 1: Sketch the obtuse scalene triangle with the given dimensions on the X-Y plane, centered at the origin.
triangle = cq.Workplane("XY").moveTo(-0.375, -0.36557).lineTo(0.375, -0.36557).lineTo(0, 0.73113).close()

# Step 2: Extrude the sketched triangle to a depth of 0.00472 units along the Z-axis to create the 3D model.
extruded_triangle = triangle.extrude(0.00472)

# Step 3 & 4: The orientation and positioning are already considered in the sketching step, as we started with the triangle centered at the origin and one angle facing upwards.
result = extruded_triangle

# Save the output as an STL file
result.val().exportStl("MCTS.stl")