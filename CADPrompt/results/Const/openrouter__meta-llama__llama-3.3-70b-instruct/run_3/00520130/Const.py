from cadquery import cq

# Step 1: Create a rectangular base plate in the X-Y plane with specified dimensions.
base = cq.Workplane("XY").rect(1.05, 0.375)

# Step 2: Extrude the rectangular base plate along the Z-axis to a specified height.
base = base.extrude(0.9)

# Step 3: Create sketches of smaller rectangles for the grooves with specified dimensions.
groove_left = cq.Workplane("XY").rect(0.6, 0.15).translate((-0.2625, 0))
groove_right = cq.Workplane("XY").rect(0.6, 0.15).translate((0.2625, 0))

# Step 4: Attach the smaller rectangle sketches to the left and right sides of the initial rectangle.
# This step is already handled by translating the groove sketches in step 3.

# Step 5: Extrude both smaller rectangles to the same height but in the opposite direction.
groove_left = groove_left.extrude(-0.9)
groove_right = groove_right.extrude(-0.9)

# Combine the base and the grooves.
result = base.union(groove_left).union(groove_right)

# Save the result as an STL file.
result.val().exportStl("Const.stl")