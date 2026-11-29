import cadquery as cq

# Main prism dimensions
length = 1.05964
width = 0.56859
height = 0.26362

# Cut-out dimensions
cut_length = length / 4  # 0.26491
cut_width = width       # 0.56859
cut_height = height * 3/4  # 0.197715

# Create the main prism
result = cq.Workplane('XY').box(length, width, height)

# Positioning for the cut-out: align at the right face, bottom, and centered in width
cut_x = (length/2) - (cut_length/2)
cut_y = 0  # Centered
cut_z = -(height/2) + (cut_height/2)

# Perform the cut
result = result.cut(
    cq.Workplane('XY')
    .transformed(offset=(cut_x, cut_y, cut_z))
    .box(cut_length, cut_width, cut_height)
)

result.val().exportStl("MCTS_with_Const.stl")