from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
rect = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.25)

# Step 2: Define the square cutout dimensions.
cutout_size = 0.25

# Step 3: Position the square cutout to align with the top edge of the rectangle and extend downward to its center.
cutout_x = 0.75 / 2 - 0.25 / 2
cutout_y = 0.5 / 2 - 0.25 / 2
cutout = cq.Workplane("XY").rect(cutout_size, cutout_size).translate((cutout_x, cutout_y)).extrude(0.25)

# Step 4: Create the square cutout on the rectangular base plate.
result = rect - cutout

# Step 5: The resulting shape is already 3D, so no need for further extrusion.
final_result = result

# Export the final result as an STL file.
final_result.val().exportStl("Const.stl")