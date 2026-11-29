import cadquery as cq
length = 1.125
width = 1.5
height = 0.039474
hole_dia = 0.059211
inset_x = 0.108553
inset_y = 0.098684
# Create base rectangle
result = cq.Workplane('XY').rect(length, width).extrude(height)
# Compute hole positions (relative to lower-left corner)
hole1_center = (-(length/2)+inset_x, -(width/2)+inset_y)
hole2_center = (-(length/2)+inset_x, (width/2)-inset_y)
# Add two holes
result = result.faces('>Z').workplane().pushPoints([hole1_center, hole2_center]).hole(hole_dia)
result.val().exportStl("MCTS_with_CoT.stl")