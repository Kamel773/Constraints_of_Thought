# Import the necessary library
from cadquery import cq

# Define the dimensions of the rectangular base
length = 0.058594
width = 0.75
height = 0.216797

# Calculate the fillet radius for the rounded corners
fillet_radius = 0.01  # Ensure the fillet radius is a positive value and not larger than the smallest dimension

# Create a 2D rectangle with the specified dimensions
rectangle = cq.Workplane("XY").rect(length, width)

# Extrude the 2D shape to create a 3D object before applying the fillet operation
extruded_rectangle = rectangle.extrude(height)

# Modify two corners on one of the longer edges by adding rounded corners with the calculated fillet radius
modified_rectangle = extruded_rectangle.faces("<Z").fillet(fillet_radius)

# Export the result as an STL file
modified_rectangle.val().exportStl("Const.stl")