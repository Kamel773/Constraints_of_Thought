from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions
length = 0.75
width = 0.375
height = 0.015611
rectangle = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Define the position of the top right corner of the rectangle
corner_x = length - 0.015625
corner_y = width - 0.015625

# Step 3: Add a small circular hole in the top right corner with specified diameter and padding
hole_diameter = 0.09375
hole_center_x = corner_x
hole_center_y = corner_y
hole_z = height / 2
hole = cq.Workplane("XY").circle(hole_diameter / 2).extrude(height)

# Step 4: Perform a subtraction operation to create the hole in the rectangular base plate
result = rectangle - hole.translate((hole_center_x, hole_center_y, hole_z))

# Export the result as an STL file
result.val().exportStl("Const.stl")