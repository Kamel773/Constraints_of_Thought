import cadquery as cq
# Dimensions
length = 0.75
width = 0.28043
height = 0.02045
cut_length = 0.318403
cut_width = 0.157741
cut_offset_w = 0.021963
# Create base prism
result = cq.Workplane("XY").box(length, width, height)
# Calculate cut-out center position relative to part center
cut_center_x = 0  # centered along length
cut_center_y = cut_offset_w  # offset above midpoint of width
cut_depth = height  # through-cut
# Cut the pocket
result = result.faces(">Z").workplane(centerOption="CenterOfMass").center(cut_center_x, cut_center_y).rect(cut_length, cut_width).cutBlind(-cut_depth)
# Rotate -90 deg about x-axis
result = result.rotate((0,0,0), (1,0,0), -90)
# The part is already centered; export to STL
result.val().exportStl("MCTS_with_Const.stl")