from cadquery import cq

# Define the dimensions of the rectangular base plate
length = 0.9
width = 1.5
height = 0.75

# Create the rectangular base plate
rectangle = cq.Workplane("XY").rect(length, width).extrude(height)

# Define the dimensions and position of the circular hole
hole_diameter = 0.45
hole_offset_x = -0.075
hole_center_x = 0 + hole_offset_x
hole_center_y = 0
hole_center_z = height / 2

# Create the circular hole
hole = cq.Workplane("XY").circle(hole_diameter / 2).extrude(height)
hole = hole.translate((hole_center_x, hole_center_y, hole_center_z - height / 2))

# Subtract the hole from the rectangular base plate
result = rectangle.cut(hole)

# Export the result as an STL file
result.val().exportStl("Const.stl")