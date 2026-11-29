import cadquery as cq

# U-shape parameters
u_length = 0.75
u_width = 0.199115
u_thickness = 0.055  # wall thickness for the U arms
u_inner_length = u_length - 2 * u_thickness

u_height = 0.165929

# Draw U-shape profile on XY
u_profile = (
    cq.Workplane('XY')
    .moveTo(-u_length / 2, -u_width / 2)
    .lineTo(-u_length / 2, u_width / 2)
    .lineTo(u_length / 2, u_width / 2)
    .lineTo(u_length / 2, -u_width / 2)
    .lineTo(u_length / 2 - u_thickness, -u_width / 2)
    .lineTo(u_length / 2 - u_thickness, u_width / 2 - u_thickness)
    .lineTo(-u_length / 2 + u_thickness, u_width / 2 - u_thickness)
    .lineTo(-u_length / 2 + u_thickness, -u_width / 2)
    .close()
)
base = u_profile.extrude(u_height)

# Square parameters
sq_w = 0.126106
sq_h = 0.225664
sq_z = u_height
# Overlap: negative means left square overlaps by 10% of its width into U corner
sq_overlap = 0.012  # how much to overlap into the U corner

# Bottom left square position (relative to U-shape corner)
sq1_x = -u_length / 2 + sq_w / 2 - sq_overlap
sq1_y = -u_width / 2 + sq_h / 2 - sq_overlap
# Bottom right square position
sq2_x = u_length / 2 - sq_w / 2 + sq_overlap
sq2_y = -u_width / 2 + sq_h / 2 - sq_overlap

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
result = base.union(left_sq).union(right_sq)

result.val().exportStl("MCTS_with_Const.stl")
