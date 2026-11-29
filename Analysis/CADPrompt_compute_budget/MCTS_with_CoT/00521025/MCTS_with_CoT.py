import cadquery as cq
# Create the base rectangle and extrude to form the main prism
prism = cq.Workplane('XY').rect(1, 0.1).extrude(1.25)
# Define parameters for the hole
hole_length = 0.5
hole_width = 0.1
hole_height = 0.075
prism_length = 1
prism_width = 0.1
prism_height = 1.25
bottom_padding = 0.25
# Calculate the center position of the hole
hole_center_x = 0  # centered horizontally
hole_center_y = 0  # centered width-wise
hole_bottom_z = -prism_height/2 + bottom_padding + hole_height/2
# Cut the hole
prism = prism.faces('>Z').workplane(origin=(0,0,-prism_height/2)).center(hole_center_x, hole_center_y).transformed(offset=(0,0,hole_bottom_z)).rect(hole_length, hole_width).extrude(hole_height, combine='cut')
# Translate the whole structure for visualization
result = prism.translate((0, 0, 0.7))
result.val().exportStl("MCTS_with_CoT.stl")