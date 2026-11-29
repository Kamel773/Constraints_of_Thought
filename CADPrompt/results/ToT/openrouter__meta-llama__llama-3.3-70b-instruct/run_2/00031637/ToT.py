from cadquery import Assembly
from cadquery import Edge
import cadquery as cq

# Define the dimensions of the original rectangular prism
length = 1.05964
width = 0.56859
height = 0.26362

cq.Workplane('XY').rect(length, width).extrude(height).val().exportStl('original_shape.stl')

# Define the dimensions of the cut-out rectangular prism
cut_out_length = length / 4
cut_out_width = width
cut_out_height = height * 3 / 4

# Create the original rectangular prism
original_shape = cq.Workplane('XY').rect(length, width).extrude(height)

# Create the cut-out rectangular prism
# The cut-out is positioned at the right side of the original shape, so we need to adjust the x-coordinate accordingly
cut_out_shape = cq.Workplane('XY').rect(cut_out_length, cut_out_width).extrude(cut_out_height)

# Position the cut-out shape at the right side of the original shape
cut_out_shape = cut_out_shape.translate((length - cut_out_length, 0, 0))

# Cut out the smaller rectangular prism from the original shape
result = original_shape.cut(cut_out_shape)

# Export the result as an STL file
result.val().exportStl('ToT.stl')