import cadquery as cq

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

# Create square base
result = cq.Workplane('XY').box(base_len, base_wid, base_height)

# Cut inner square pocket from top, keeping the top face
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').rect(pocket_len, pocket_wid).cutBlind(-pocket_depth)

# Add centered bottom cylinder (circle extruded from bottom face)
bot_cyl_z_offset = -base_height/2  # bottom face location
result = result.union(
    cq.Workplane('XY').center(0,0).workplane(offset=bot_cyl_z_offset)
    .circle(bot_cyl_dia/2).extrude(bot_cyl_height)
)

# Four small cylinders (posts) on top, at corners
corner_margin = 0.01  # margin from edge
corner_offset_x = base_len/2 - corner_cyl_dia/2 - corner_margin
corner_offset_y = base_wid/2 - corner_cyl_dia/2 - corner_margin
corner_positions = [
    ( corner_offset_x,  corner_offset_y),
    ( corner_offset_x, -corner_offset_y),
    (-corner_offset_x,  corner_offset_y),
    (-corner_offset_x, -corner_offset_y)
]
top_z_offset = base_height/2  # top face location
for x, y in corner_positions:
    cyl = (
        cq.Workplane('XY').center(x, y).workplane(offset=top_z_offset)
        .circle(corner_cyl_dia/2).extrude(corner_cyl_height)
    )
    result = result.union(cyl)

result.val().exportStl("MCTS_with_Const.stl")
