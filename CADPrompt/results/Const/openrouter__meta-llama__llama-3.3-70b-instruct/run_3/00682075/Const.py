from cadquery import cq

# Step 1: Create the base level rectangle of the pedestal.
base_length = 0.75
base_width = 0.5
base = cq.Workplane("XY").rect(base_length, base_width).extrude(0.1)

# Step 2: Create the second level rectangle of the pedestal, smaller than the base.
second_length = base_length - 0.25
second_width = base_width
second = cq.Workplane("XY").rect(second_length, second_width).translate((0, -base_width)).extrude(0.1)

# Step 3: Create the third level rectangle of the pedestal, even smaller than the second.
third_length = base_length - 0.25 * 2
third_width = base_width
third = cq.Workplane("XY").rect(third_length, third_width).translate((0, -base_width * 2)).extrude(0.1)

# Step 4: Connect the three rectangles to form a closed shape, representing the side profile of the pedestal.
profile = base.union(second).union(third)

# Step 5: Extrude the side profile to create the 3D model of the pedestal.
model = profile

# Step 6: Translate the final 3D model to the specified position.
final_model = model.translate((0.375, -0.25, -0.020659))

# Export the final model as an STL file.
final_model.val().exportStl("Const.stl")