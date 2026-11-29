from cadquery import cq

# Create a sketch of a square with each side measuring0.32592 units
square = cq.Workplane("XY").rect(0.32592,0.32592)

# Create a sketch of a right-angle triangle using the polygon method with the correct number of sides
triangle = cq.Workplane("XY").polygon(3, 0.32592)

# Alternatively, you can use the polyline method to draw the triangle
# triangle = cq.Workplane("XY").polyline([(0, 0), (0.32592,0), (0, 0.32592)]).close()

# Attach the triangle to the top of the square
combined = square.union(triangle.translate((0, 0.32592, 0)))

# Extrude the combined sketch by 023387 units to form the 3D object
obj = combined.extrude(0.023387)

# Save the output as an STL file
obj.val().exportStl("CoT_RS.stl")