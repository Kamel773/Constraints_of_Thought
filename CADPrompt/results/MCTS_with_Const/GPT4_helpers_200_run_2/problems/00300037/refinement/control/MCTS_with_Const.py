import cadquery as cq

# U-shape parameters
gu_length = 0.75
gu_width = 0.199115
gu_height = 0.165929
gu_wall = 0.055

gu_outer_x = gu_length

gu_outer_y = gu_width

gu_inner_x = gu_length - 2 * gu_wall

gu_inner_y = gu_width - gu_wall

# Draw outer rectangle
u = (
    cq.Workplane('XY')
    .rect(gu_outer_x, gu_outer_y)
    .rect(gu_inner_x, gu_inner_y)
    .extrude(gu_height)
)
# Remove the inner rectangle from the top (to make U)
u = (
    cq.Workplane('XY')
    .add(u)
    .faces('>Z').workplane()
    .rect(gu_inner_x, gu_inner_y)
    .cutBlind(-gu_height)
)
# Now cut the bottom to make the U open on the bottom
top_cut_y = gu_outer_y/2 - gu_wall  # Distance from center to top of wall
bottom_cut_y = -gu_outer_y/2 + gu_wall
u = (
    cq.Workplane('XY')
    .add(u)
    .faces('>Y').workplane(centerOption='CenterOfBoundBox')
    .transformed(offset=(0, bottom_cut_y - gu_inner_y/2, 0))
    .rect(gu_inner_x, gu_inner_y)
    .cutBlind(gu_wall)
)

# Square parameters
sq_w = 0.126106
sq_h = 0.225664
sq_z = gu_height
sq_overlap = 0.012

# Bottom left square position
sq1_x = -gu_length/2 + sq_w/2 - sq_overlap
sq1_y = -gu_width/2 + sq_h/2 - sq_overlap
# Bottom right square position
sq2_x = gu_length/2 - sq_w/2 + sq_overlap
sq2_y = -gu_width/2 + sq_h/2 - sq_overlap

# Add left square
left_sq = (
    cq.Workplane('XY')
    .center(sq1_x, sq1_y)
    .rect(sq_w, sq_h)
    .extrude(sq_z)
)
# Add right square
right_sq = (
    cq.Workplane('XY')
    .center(sq2_x, sq2_y)
    .rect(sq_w, sq_h)
    .extrude(sq_z)
)

# Combine all solids
result = u.union(left_sq).union(right_sq)

result.val().exportStl("MCTS_with_Const.stl")
