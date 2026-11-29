from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY")

# Define the dimensions of the original rectangular prism
length = 1.05964
width = 0.56859
height = 0.26362

cut_length = length / 4
cut_width = width  
cut_height = height * 3 / 4

# Create the original rectangular prism
prism = (cq.Workplane("XY")
           .rect(length, width)
           .extrude(height)
          )

# Create the cut-out rectangular prism
cut_out = (cq.Workplane("XY")
             .rect(cut_length, cut_width)  
             .extrude(cut_height)
             .translate((length - cut_length, 0, height - cut_height))
            )

# Subtract the cut-out from the original prism
final_prism = prism - cut_out

# Save the final result as an STL file
final_prism.val().exportStl("CoT.stl")