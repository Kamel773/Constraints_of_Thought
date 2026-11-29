from cadquery import cq

# Step 1: Create a rectangular prism with specified dimensions.
length = 0.75
width = 0.28043
height = 0.02045
larger_prism = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Create a smaller rectangular cut-out with specified dimensions.
cut_length = 0.318403
cut_width = 0.157741
cut_out = cq.Workplane("XY").rect(cut_length, cut_width).extrude(height)

# Step 3: Position the cut-out centered along the length of the larger rectangle.
cut_center_x = length / 2
cut_center_y = width / 2 + 0.021963
cut_out = cut_out.translate((cut_center_x - cut_length/2, cut_center_y - cut_width/2, 0))

# Step 4: Create the cut-out within the larger rectangular prism.
result = larger_prism.cut(cut_out)

# Step 5: Rotate the entire part by -90 degrees around the x-axis.
result = result.rotate((1, 0, 0), (0, 0, 0), -90)

# Step 6: Adjust the position of the part to be centered and aligned properly in 3D space.
result = result.translate((-length/2, -width/2, -height/2))

# Export the result as an STL file.
result.val().exportStl("Const.stl")