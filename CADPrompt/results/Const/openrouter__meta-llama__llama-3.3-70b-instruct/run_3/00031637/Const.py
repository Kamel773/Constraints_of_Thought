from cadquery import cq

# Define the dimensions of the original rectangular prism
length = 1.05964
width = 0.56859
height = 0.26362

cut_out_length = length / 4
cut_out_width = width
cut_out_height = height * 3 / 4
cut_out_x = length - cut_out_length

# Create the original rectangular prism
original = (cq.Workplane("XY")
              .rect(length, width)
              .extrude(height))

# Create the cut-out rectangular prism
cut_out = (cq.Workplane("XY")
              .rect(cut_out_length, cut_out_width)
              .extrude(cut_out_height))

# Position the cut-out prism on the right side of the original prism
cut_out = cut_out.translate((cut_out_x, 0, 0))

# Perform the subtraction to create the final shape
result = original.cut(cut_out)

# Export the final shape as an STL file
result.val().exportStl("Const.stl")