from cadquery import cq

# Define the dimensions of the rectangular plate
length = 1.16102
width = 0.0729
height = 1.5

# Define the position of the left hole from the left edge of the rectangle
left_hole_distance_from_left_edge = 0.252909

# Define the position of the right hole from the right edge of the rectangle
right_hole_distance_from_right_edge = 0.127776

# Define the vertical position of both holes from the top of the rectangle
holes_distance_from_top = 0.595655

# Define the diameter of the holes
hole_diameter = 0.072899

# Create a rectangular base plate with the specified dimensions
plate = cq.Workplane("XY").rect(length, width).extrude(height)

# Cut out the left hole from the rectangular plate, considering its position and diameter
left_hole = plate.faces("+Z").workplane(holes_distance_from_top).move(left_hole_distance_from_left_edge - length/2, 0).hole(hole_diameter/2)

# Cut out the right hole from the rectangular plate, considering its position and diameter
right_hole = plate.faces("+Z").workplane(holes_distance_from_top).move(right_hole_distance_from_right_edge - length/2 + length, 0).hole(hole_diameter/2)

# Export the resulting solid object as an STL file
result = right_hole.val()
result.exportStl("Const.stl")