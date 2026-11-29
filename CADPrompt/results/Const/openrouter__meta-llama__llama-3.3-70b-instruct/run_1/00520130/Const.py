from cadquery import cq

# Step 1: Create a rectangular base plate in the X-Y plane with specified dimensions.
rect = cq.Workplane("XY").rect(1.05, 0.375)

# Step 2: Extrude the rectangle along the Z-axis to a specified height.
base_plate = rect.extrude(0.9)

# Step 3: Create sketches of smaller rectangles with specified dimensions for the grooves.
groove_rect_left = cq.Workplane("XY").rect(0.6, 0.15).translate((-0.425, 0))
groove_rect_right = cq.Workplane("XY").rect(0.6, 0.15).translate((0.425, 0))

# Step 4: Attach the sketches of smaller rectangles to the left and right sides of the initial rectangle.
# No explicit attachment needed, as we will extrude them separately

# Step 5: Extrude the smaller rectangles to the same height but in the opposite direction to create the grooves.
groove_left = groove_rect_left.extrude(-0.9)
groove_right = groove_rect_right.extrude(-0.9)

# Combine all the parts into a single solid object
result = base_plate.union(groove_left).union(groove_right)

# Export the solid object as an STL file
result.val().exportStl("Const.stl")