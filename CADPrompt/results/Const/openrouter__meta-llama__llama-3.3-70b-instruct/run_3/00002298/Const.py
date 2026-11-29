from cadquery import cq

# Step 1: Create a rectangular prism with specified dimensions.
length = 0.75
width = 0.28043
height = 0.02045
prism = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Create a smaller rectangular cut-out with specified dimensions.
cutout_length = 0.318403
cutout_width = 0.157741
cutout = cq.Workplane("XY").rect(cutout_length, cutout_width).extrude(height)

# Step 3: Position the cut-out centered along the length of the larger rectangle.
cutout_x = length / 2 - cutout_length / 2
cutout = cutout.translate((cutout_x, 0, 0))

# Step 4: Offset the cut-out slightly above the midpoint of the width of the larger rectangle.
cutout_y = width / 2 + 0.021963
cutout = cutout.translate((0, cutout_y, 0))

# Step 5: Center the cut-out along the height of the larger rectangle.
cutout_z = height / 2
cutout = cutout.translate((0, 0, cutout_z))

# Step 6: Perform a Boolean subtraction to create the cut-out within the larger prism.
result = prism.cut(cutout)

# Step 7: Rotate the entire part by -90 degrees around the x-axis.
result = result.rotate((1, 0, 0), (0, 0, 0), -90)

# Step 8: Adjust the position of the part to be centered and aligned properly in the 3D space.
result = result.translate((-length/2, -width/2, -height/2))

# Export the result as an STL file.
result.val().exportStl("Const.stl")