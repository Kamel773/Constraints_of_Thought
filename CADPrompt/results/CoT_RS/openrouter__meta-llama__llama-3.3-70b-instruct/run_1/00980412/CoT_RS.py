from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane()

# Create a sketch for the right-angled triangle
triangle = cq.Sketch()
triangle.segment((0, 0), (0.037173, 0))
triangle.segment((0.037173, 0), (0, 0.759401))
triangle.segment((0, 0.759401), (0, 0))

# Create a face from the sketch and extrude it to form the 3D object
obj = triangle.push().extrude(-0.015931)

# Create a hollow right-angled triangle by subtracting the inner triangle from the outer triangle
inner_triangle = cq.Sketch()
inner_triangle.segment((0.001, 001), (0.037173- 0.001, 0.001))
inner_triangle.segment((0.037173- 0.001, 0.001), (0.001, 0.759401 - 0.001))
inner_triangle.segment((0.001, 0.759401 - 0.001), (0.001, 01))
inner_obj = inner_triangle.push().extrude(-0.015931)
result = obj - inner_obj

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")