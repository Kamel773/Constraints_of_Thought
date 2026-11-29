import cadquery as cq
# Main prism dimensions
main_length = 0.75
main_width = 0.28043
main_height = 0.02045
# Cut-out dimensions
cut_length = 0.318403
cut_width = 0.157741
# Offset for cut-out along width
offset_above_mid = 0.021963
# Create main solid
result = cq.Workplane("XY").box(main_length, main_width, main_height)
# Calculate center position for cut-out on top face
cut_center_x = 0  # Centered along length
# The top face center is at y=0; to offset above midpoint, move in +Y direction
cut_center_y = offset_above_mid
# Cut the pocket through the solid from the top face
top_face = result.faces(">Z")
result = top_face.workplane(centerOption="CenterOfMass").center(cut_center_x, cut_center_y).rect(cut_length, cut_width).cutBlind(-main_height)
# Rotate the entire part by -90 deg around X axis
result = result.rotate((0, 0, 0), (1, 0, 0), -90)
# Export to STL
result.val().exportStl("MCTS_with_Const.stl")
