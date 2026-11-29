from cadquery import cq

cq = cq
# Define the dimensions of the trapezoid
length = 0.75
width = 0.340821
height = 0.031444
right_margin = 0.16366
left_margin = 0.117823
hole_offset = 0.047166

# Create the trapezoid shape
trapezoid = (cq.Workplane('XY').rect(length, width)
                .extrude(height)
                .translate((left_margin, -right_margin, 0)))

# Create the trapezoidal hole
hole = (cq.Workplane('XY').rect(length - 2 * hole_offset, width - 2 * hole_offset)
                 .extrude(height)
                 .translate((left_margin + hole_offset, -right_margin + hole_offset, 0)))

# Subtract the hole from the trapezoid to create the final shape
result = trapezoid.cut(hole)

# Save the result to an STL file
result.val().exportStl('ToT.stl')