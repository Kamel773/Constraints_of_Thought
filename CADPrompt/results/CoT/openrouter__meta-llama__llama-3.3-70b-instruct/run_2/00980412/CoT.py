from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane()

# Create a hollow right-angled triangle sketch
triangle = cq.Workplane().moveTo(0, 0).lineTo(0.037173, 0).lineTo(0, 0.759401).close()

# Create a hollow triangle by making the inner loop
inner_triangle = cq.Workplane().moveTo(1, 0.001).lineTo(0.036173, 0.001).lineTo(0.001, 0.758401).close()

# Extrude the sketch to a thickness of 0.015931 units
result = triangle.extrude(0.015931)
result = result.cut(inner_triangle.extrude(0.015931))

# Save the output as an STL file
result.val().exportStl("CoT.stl")