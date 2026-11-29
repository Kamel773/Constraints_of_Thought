from cadquery import cq

# Create a new CadQuery object
result = cq.Workplane("XY").polygon(3, 0.150756, False)

# Define the points of the isosceles triangle
p1 = (-0.075378, 0)
p2 = (0.075378, 0)
p3 = (0, 1.5)

# Create the isosceles triangle
triangle = cq.Workplane("XY").polyline([p1, p2, p3, p1]).close()

# Extrude the triangle to form a 3D object
result = triangle.extrude(0.188445)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")