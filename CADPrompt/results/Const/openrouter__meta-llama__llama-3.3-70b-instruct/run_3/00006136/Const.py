from cadquery import cq

# Create a right triangle with specified base and height
triangle = cq.Workplane("XY").moveTo(0, 0).lineTo(1.04094, 0).lineTo(14094, 0.465517).close()

# Extrude the right triangle to form a 3D object
extruded_triangle = triangle.extrude(0.75)

# Define the resulting 3D object as the final CAD model
result = extruded_triangle

# Export the final CAD model as an STL file
result.val().exportStl("Const.stl")