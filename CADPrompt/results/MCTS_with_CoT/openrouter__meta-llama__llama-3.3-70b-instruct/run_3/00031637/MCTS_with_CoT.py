import cadquery as cq
# Define the original dimensions
length = 1.05964
width = 0.56859
height = 0.26362
# Calculate the cut-out dimensions based on the specified proportions
cut_out_length = length / 4
cut_out_height = height * 3 / 4
# Create the original rectangular prism
result = (cq.Workplane('XY').rect(length, width).extrude(height))
# Cut out the smaller rectangular prism from the right side
result = result.faces('>X').workplane().rect(cut_out_length, width).cutBlind(cut_out_height)
# Export the final solid as an STL file
result.val().exportStl("MCTS_with_CoT.stl")