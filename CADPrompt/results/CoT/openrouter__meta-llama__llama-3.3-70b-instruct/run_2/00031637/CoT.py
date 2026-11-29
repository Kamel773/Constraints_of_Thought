from cadquery import cq

# Define the dimensions of the original rectangular prism
length = 1.05964
width = 0.56859
height = 0.26362

cutout_length = length / 4
cutout_width = width
cutout_height = height * 3 / 4

# Create the original rectangular prism
rect_prism = cq.Workplane("XY").rect(length, width).extrude(height)

# Create the cut-out rectangular prism
cutout = cq.Workplane("XY").rect(cutout_length, cutout_width).extrude(cutout_height)

# Position the cut-out on the right side of the original prism
cutout = cutout.translate((length - cutout_length, 0, 0))

# Cut out the smaller prism from the original prism
result = rect_prism.cut(cutout)

# Save the result to an STL file
result.val().exportStl("CoT.stl")