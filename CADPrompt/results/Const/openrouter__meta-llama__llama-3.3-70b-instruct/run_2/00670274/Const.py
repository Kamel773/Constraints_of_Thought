from cadquery import cq

# Step 1: Define the main rectangular object with specified dimensions.
length = 0.333015
width = 0.908225
height = 0.006055
rectangle = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Create a small square cutout for subtraction from the main rectangle.
cutout_length = 0.090822
cutout_width = 0.090822
cutout_height = 0.006055
cutout = cq.Workplane("XY").rect(cutout_length, cutout_width).extrude(cutout_height)

# Step 3: Position the first cutout at the top-left corner of the rectangle.
cutout1 = cutout.translate((0, width / 2 - cutout_width / 2, 0))

# Step 4: Position the second cutout at the top-right corner of the rectangle.
cutout2 = cutout.translate((length - cutout_length, width / 2 - cutout_width / 2, 0))

# Step 5: Position the third cutout at the bottom-left corner of the rectangle.
cutout3 = cutout.translate((0, -width / 2 + cutout_width / 2, 0))

# Step 6: Position the fourth cutout at the bottom-right corner of the rectangle.
cutout4 = cutout.translate((length - cutout_length, -width / 2 + cutout_width / 2, 0))

# Step 7: Subtract all cutouts from the main rectangle to create the final object.
result = rectangle - cutout1 - cutout2 - cutout3 - cutout4

# Export the final object as an STL file.
result.val().exportStl("Const.stl")