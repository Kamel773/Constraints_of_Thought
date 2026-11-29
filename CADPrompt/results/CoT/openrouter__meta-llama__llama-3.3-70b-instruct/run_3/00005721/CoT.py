from cadquery import cq

t = cq
# Create a workplane at the origin
wp = cq.Workplane("XY").center(0, 0)

# Create a 3-Point Polygon (triangle)
triangle = wp.polygon(3, 1.5)

# Extrude the triangle to create a 3D object
result = triangle.extrude(0.00472)

# Save the result to an STL file
result.val().exportStl("CoT.stl")