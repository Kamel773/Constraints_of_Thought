import cadquery as cq

length = 1.05964
width = 0.56859
height = 0.26362

cut_length = length / 4  # 0.26491
cut_width = width       # 0.56859
cut_height = height * 3/4  # 0.197715

# According to the request, the cut-out length should be approximately 0.206758 units and cut_height approximately 0.186082 units.
cut_length = 0.206758
cut_height = 0.186082

# Create the main prism
result = cq.Workplane('XY').box(length, width, height)

# Positioning for the cut-out: align at the right face (positive X), bottom (negative Z), and centered in width
cut_x = (length/2) - (cut_length/2)
cut_y = 0
cut_z = -(height/2) + (cut_height/2)

result = result.cut(
    cq.Workplane('XY')
    .transformed(offset=(cut_x, cut_y, cut_z))
    .box(cut_length, cut_width, cut_height)
)

result.val().exportStl("MCTS_with_Const.stl")
