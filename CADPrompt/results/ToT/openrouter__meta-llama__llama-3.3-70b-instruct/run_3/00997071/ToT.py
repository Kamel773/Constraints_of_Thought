# Import the necessary libraries
from cadquery import cq

# Create a new CadQuery assembly
result = cq

# Define the dimensions of the main rectangle
main_length = 0.636792
main_width = 0.56638

# Define the dimensions of the smaller rectangles
small_length = 0.636792 + 0.113207*2
small_width = 0.141509

# Define the height of the extrusion
height = 0.099057

# Define the diameter of the circular hole
diameter = 0.318396

# Create the main rectangle
main_rect = cq.Workplane("XY").rect(main_length, main_width).extrude(height)

# Create the smaller rectangles
small_rect1 = cq.Workplane("XY").rect(small_length, small_width).translate((-(small_length - main_length)/2, 0)).extrude(height)
small_rect2 = cq.Workplane("XY").rect(small_length, small_width).translate(((small_length - main_length)/2, 0)).extrude(height)

# Combine the main rectangle and the smaller rectangles
combined_shape = main_rect.union(small_rect1).union(small_rect2)

# Cut a circular hole through the center of the extruded object
cq_workplane = combined_shape.faces("+Z").hole(diameter/2)

# Save the output as an STL file
cq_workplane.val().exportStl("ToT.stl")