from cadquery import cq

# Create the original rectangular prism
original_prism = (cq.Workplane("XY")
                     .rect(1.05964, 0.56859)
                     .extrude(0.26362)
                     )

# Create the cut-out rectangular prism
# Calculate the dimensions of the cut-out prism
cut_out_length = 1.05964 / 4
cut_out_width = 0.56859
cut_out_height = 0.26362 * 3 / 4
cut_out_prism = (cq.Workplane("XY")
                   .rect(cut_out_length, cut_out_width)
                   .extrude(cut_out_height)
                   .translate((1.05964 - cut_out_length, 0, 0))
                   )

# Subtract the cut-out prism from the original prism
final_shape = original_prism - cut_out_prism

# Export the final shape as an STL file
final_shape.val().exportStl("CoT_RS.stl")