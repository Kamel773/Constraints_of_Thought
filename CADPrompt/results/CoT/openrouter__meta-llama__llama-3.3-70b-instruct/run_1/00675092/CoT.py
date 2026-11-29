from cadquery import Assembly, Workplane

# Create a new CadQuery assembly
result = Assembly()

# Create a right triangular prism with specific dimensions
triangle = Workplane("ZX").lineTo(0.75, 0).lineTo(0, 0.75).close().extrude(-0.03)

# Center the triangle along the Y-axis
triangle = triangle.translate((0, 0, 0))

# Add the triangle to the assembly
result = result.add(triangle)

# Save the output with.val().exportStl("CoT.stl")
result.val().exportStl("CoT.stl")