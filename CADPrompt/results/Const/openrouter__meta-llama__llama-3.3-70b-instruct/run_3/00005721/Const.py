from cadquery import cq

# Define the dimensions of the triangle
length = 1.5
width = 0.73113
depth = 0.00472

# Create a 2D triangle with the specified dimensions
triangle = cq.Workplane("XY").polygon(3, length)

# Extrude the 2D triangle to create a 3D model
triangle = triangle.extrude(depth)

# Fillet the edges of the 3D triangle
triangle = triangle.edges("<>|`).fillet(0.1)

# Orient the triangle with one angle facing upwards
triangle = triangle.rotate((0,0,0), (0,0,1), 60)

# Center the 3D triangle
triangle = triangle.translate((0, 0, -depth/2))

# Export the 3D model as an STL file
triangle.val().exportStl("Const.stl")