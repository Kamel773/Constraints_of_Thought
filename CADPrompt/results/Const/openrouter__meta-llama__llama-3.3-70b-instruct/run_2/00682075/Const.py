from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions
base_plate = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.25)

# Step 2: Draw a second rectangle on top of the base plate, representing the second step
second_step = cq.Workplane("XY").rect(0.75 - 0.25, 0.5).translate((0, 0.5)).extrude(0.25)

# Step 3: Draw a third rectangle on top of the second step, representing the third step
third_step = cq.Workplane("XY").rect(0.75 - 0.25*2, 0.5).translate((0, 0.5 + 0.5)).extrude(0.25)

# Step 4: Connect the three rectangles to form a closed shape
profile = base_plate.union(second_step).union(third_step)

# Step 5: No need to extrude the profile again
model = profile

# Step 6: Translate the final model to the specified position
model = model.translate((0.375, -0.25, -0.020659))

# Export the model as an STL file
model.val().exportStl("Const.stl")