from cadquery import cq

# Step 1: Create a rectangular prism with specified dimensions.
length = 1.05964
width = 0.56859
height = 0.26362
original = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Calculate dimensions for the cut-out prism.
cut_length = length / 4
cut_width = width
cut_height = height * 3 / 4

# Step 3: Position the cut-out prism on the right side of the original prism.
cut_out = cq.Workplane("XY").rect(cut_length, cut_width).extrude(cut_height).translate((length - cut_length, 0, 0))

# Step 4: Perform Boolean subtraction to cut out the smaller prism from the original.
result = original.cut(cut_out)

# Export the result as an STL file.
result.val().exportStl("Const.stl")