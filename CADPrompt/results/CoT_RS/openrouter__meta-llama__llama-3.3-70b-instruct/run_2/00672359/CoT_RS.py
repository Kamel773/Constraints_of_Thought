from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY")

# Create a sketch of a square with each side measuring 0.32592 units
square = cq.Sketch()
square = square.rect(0.32592,0.32592)

# Create a right-angle triangle sketch with sides matching the square's sides
triangle = cq.Sketch()
triangle = triangle.move((0,0)).line((0.32592,0)).line((0.32592,0.32592)).close()

# Combine the square and triangle sketches
combined_sketch = square.union(triangle)

# Extrude the combined sketch by 0.023387 units
result = cq.Workplane(combined_sketch).extrude(0.023387)

# Save the output as an STL file
result.val().exportStl("CoT_RS.stl")