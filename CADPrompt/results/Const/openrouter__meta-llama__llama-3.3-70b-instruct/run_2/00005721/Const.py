from cadquery import cq

# Define the dimensions of the triangle
length = 1.5
width = 0.73113
deep = 0.00472

# Create a 2D triangle shape with the given dimensions
triangle = cq.Workplane("XY").moveTo(-length/2, -width/2).lineTo(length/2, -width/2).lineTo(0, width/2).close()

# Orient the triangle to have one angle facing upwards
oriented_triangle = triangle

# Extrude the 2D triangle shape into a 3D object
extruded_triangle = oriented_triangle.extrude(deep)

# Center the 3D triangle object
centered_triangle = extruded_triangle

# Export the solid object as an STL file
centered_triangle.val().exportStl("Const.stl")