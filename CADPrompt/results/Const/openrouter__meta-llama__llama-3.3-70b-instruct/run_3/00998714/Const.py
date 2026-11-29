from cadquery import cq

# Define the side length of the equilateral triangle
side_length = 0.929516

# Define the diameter of the semicircular cutout
semicircle_diameter = (2/3) * side_length

# Create a new CadQuery workplane
triangle = cq.Workplane('XY').polygon(3, side_length)

# Cut out a semicircle from the bottom corner of the triangle
triangle = triangle.edges().fillet(semicircle_diameter/10)

# Extrude the sketch to a height of 0.3 units to create a 3D object
result = triangle.extrude(0.3)

# Export the result as an STL file
result.val().exportStl('Const.stl')