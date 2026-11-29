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

# Create the square base
result = cq.Workplane('XY').box(base_len, base_wid, base_height)

# Hollow out the inside by cutting a square pocket from the top (do not remove the top)
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').rect(pocket_len, pocket_wid).cutBlind(-pocket_depth)

# Create the centered bottom circle (cylinder)
result = result.faces('<Z').workplane(centerOption='CenterOfBoundBox').circle(bot_cyl_dia/2).extrude(bot_cyl_height)

# Four corner cylinders on top (additive)
# Margin so the circles are near but not on the very edge
margin = 0.01
x_offset = (base_len/2) - (corner_cyl_dia/2) - margin
y_offset = (base_wid/2) - (corner_cyl_dia/2) - margin
corner_locations = [
    ( x_offset,  y_offset),
    ( x_offset, -y_offset),
    (-x_offset,  y_offset),
    (-x_offset, -y_offset)
]
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').pushPoints(corner_locations).circle(corner_cyl_dia/2).extrude(corner_cyl_height)

result.val().exportStl("MCTS_with_Const.stl")
