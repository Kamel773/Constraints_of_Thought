from cadquery import cq

# Define the main rectangular object with specified dimensions.
length = 0.333015
width = 0.908225
height = 0.006055
rectangle = cq.Workplane("XY").rect(length, width).extrude(height)

# Create a small square cutout for subtraction from the main rectangle.
cutout_length = 0.090822
cutout_width = 0.090822
cutout_height = 0.006055
cutout = cq.Workplane("XY").rect(cutout_length, cutout_width).extrude(cutout_height)

# Position the first cutout at the top-left corner of the rectangle.
cutout1 = cutout.translate((0, 0, 0))

# Position the second cutout at the top-right corner of the rectangle.
cutout2 = cutout.translate((width - cutout_length, 0, 0))

# Position the third cutout at the bottom-left corner of the rectangle.
cutout3 = cutout.translate((0, length - cutout_length, 0))

# Position the fourth cutout at the bottom-right corner of the rectangle.
cutout4 = cutout.translate((width - cutout_length, length - cutout_length, 0))

# Subtract the four cutouts from the main rectangular object.
result = rectangle - cutout1 - cutout2 - cutout3 - cutout4

# Export the result as an STL file.
result.val().exportStl("Const.stl")