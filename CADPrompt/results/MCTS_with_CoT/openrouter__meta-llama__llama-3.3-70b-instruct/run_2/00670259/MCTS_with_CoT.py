import cadquery as cq
# Define the dimensions
length = 0.06
width = 0.06
height = 0.75
padding = 0.0045
# Calculate the inner dimensions
inner_length = length - 2 * padding
inner_width = width - 2 * padding
# Create the outer rectangular solid
outer_solid = cq.Workplane("XY").rect(length, width).extrude(height)
# Create the inner rectangular solid
inner_solid = cq.Workplane("XY").rect(inner_length, inner_width).extrude(height)
# Subtract the inner solid from the outer solid to form the hollow pipe
pipe = outer_solid.cut(inner_solid)
# Export the final solid as an STL file
pipe.val().exportStl("MCTS_with_CoT.stl")