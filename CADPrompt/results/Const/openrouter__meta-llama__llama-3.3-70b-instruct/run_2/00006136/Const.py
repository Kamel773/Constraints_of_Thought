from cadquery import cq

# Define the base length and height of the right triangle
base_length = 1.04094
height = 0.465517

# Create a right triangle using the defined base length and height
triangle = (cq.Workplane("XY")
              .lineTo(base_length, 0)
              .lineTo(base_length, height)
              .lineTo(0, height)
              .lineTo(0, 0)
              .close())

# Extrude the right triangle by 0.75 units to form a 3D object
result = triangle.extrude(0.75)

# Export the resulting 3D object as an STL file
result.val().exportStl("Const.stl")