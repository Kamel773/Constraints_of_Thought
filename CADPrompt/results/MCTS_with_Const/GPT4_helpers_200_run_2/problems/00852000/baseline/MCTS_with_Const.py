import cadquery as cq

# Dimensions
base_len = 0.830095
base_wid = 0.830095
base_height = 0.1703531
pocket_len = 0.676879
pocket_wid = 0.676879
pocket_depth = 0.105467
bot_cyl_dia = 0.327945
bot_cyl_height = 0.105467
corner_cyl_dia = 0.25606
corner_cyl_height = 0.094448

# Square base
result = cq.Workplane('XY').box(base_len, base_wid, base_height)

# Centered square pocket from top
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').rect(pocket_len, pocket_wid).cutBlind(-pocket_depth)

# Centered bottom circle (cylinder)
result = result.faces('<Z').workplane(centerOption='CenterOfBoundBox').circle(bot_cyl_dia/2).extrude(bot_cyl_height)

# Four corner cylinders on top
corner_offset = (base_len/2 - corner_cyl_dia/2 - 0.01, base_wid/2 - corner_cyl_dia/2 - 0.01)  # 0.01 margin from edge
corners = [
    ( corner_offset[0],  corner_offset[1]),
    ( corner_offset[0], -corner_offset[1]),
    (-corner_offset[0],  corner_offset[1]),
    (-corner_offset[0], -corner_offset[1])
]
for x, y in corners:
    result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').center(x, y).circle(corner_cyl_dia/2).extrude(corner_cyl_height)

result.val().exportStl("MCTS_with_Const.stl")