from cadquery import cq

# Define the dimensions of the trapezoid
length = 0.75
width = 0.340821
height = 0.031444
right_margin = 0.16366
left_margin = 0.117823
hole_offset = 0.047166

# Create a new CadQuery assembly
trapezoid = cq.Workplane("XY").rect(length, width).extrude(height)

# Create the trapezoidal hole
hole = cq.Workplane("XY").rect(length - 2 * hole_offset, width - 2 * hole_offset).extrude(height)

# Subtract the hole from the trapezoid to create the final 3D object
final_object = trapezoid.cut(hole)

# Save the final object to an STL file
final_object.val().exportStl("CoT_RS.stl")