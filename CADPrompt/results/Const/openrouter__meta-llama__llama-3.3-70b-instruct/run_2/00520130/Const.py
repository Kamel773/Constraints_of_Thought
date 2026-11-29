from cadquery import cq

# Step 1: Create a rectangular base plate in the X-Y plane with specified dimensions.
base_plate = cq.Workplane("XY").rect(1.05, 0.375)

# Step 2: Extrude the rectangular base plate along the Z-axis to the specified height.
base_plate = base_plate.extrude(0.9)

# Step 3: Create sketches of smaller rectangles for the grooves with specified dimensions.
groove = cq.Workplane("XY").rect(0.6, 0.15)

# Step 4: Attach the sketches of the smaller rectangles to the left and right sides of the initial rectangle.
left_groove = base_plate.faces("<X").workplane().moveTo(-0.525, 0).rect(0.6, 0.15).extrude(-0.9)
right_groove = base_plate.faces(">X").workplane().moveTo(0.525, 0).rect(0.6, 0.15).extrude(-0.9)

# Step 5: Combine the base plate and the grooves.
result = base_plate.union(left_groove).union(right_groove)

# Export the result as an STL file.
result.val().exportStl("Const.stl")