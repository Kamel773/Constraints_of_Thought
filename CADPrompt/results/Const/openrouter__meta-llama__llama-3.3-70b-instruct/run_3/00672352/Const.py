from cadquery import cq

# Step 1: Create a rectangular base plate with specific dimensions.
rect_base = cq.Workplane("XY").rect(0.75, 0.375).extrude(0.015611)

# Step 2: Define the position of the circular hole in the top right corner.
hole_diameter = 0.09375
hole_padding = 0.015625
hole_x = 0.75 - hole_padding - hole_diameter/2
hole_y = 0.015611 - hole_padding - hole_diameter/2

# Step 3: Create the circular hole in the rectangular base plate.
hole = cq.Workplane("XY").circle(hole_diameter/2).extrude(0.015611).translate((hole_x, hole_y, 0))

# Step 4: Perform a subtractive Boolean operation to remove the hole from the rectangular base plate.
result = rect_base.cut(hole)

# Export the result as an STL file
result.val().exportStl("Const.stl")