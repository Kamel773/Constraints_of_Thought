from cadquery import cq

# Create the main square
main_square = (cq.Workplane("XY")
                 .rect(1.5, 1.5)
                 .extrude(0.0255))

# Create the smaller empty rectangle in the center
smaller_rect = (cq.Workplane("XY")
                 .rect(0.12, 0.24)
                 .extrude(0.0255))

# Subtract the smaller rectangle from the main square
result = main_square - smaller_rect

# Save the result to an STL file
result.val().exportStl("CoT.stl")