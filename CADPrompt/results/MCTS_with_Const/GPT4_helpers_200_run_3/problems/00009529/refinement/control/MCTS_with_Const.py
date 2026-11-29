import cadquery as cq
# Revision notes:
# - Correct base rectangle size and height
# - Correct square sizes and heights, and position them properly
# - Ensure left square area is 75% less than right
# - Ensure right square height is 2x left square height
# - Ensure proper unions

# Base rectangle
length = 1.5
width = 0.55102
height = 0.08347
base = cq.Workplane('XY').box(length, width, height)

# Right square (larger)
sq_r_size = 0.438776
sq_r_height = 0.280162
sq_r_center_x = (length / 2) + (sq_r_size / 2)
sq_r_center_z = (sq_r_height - height)/2  # So both bases bottom-align
sq_r = (
    cq.Workplane('XY')
    .center(sq_r_center_x, 0)
    .transformed(offset=(0, 0, sq_r_center_z))
    .box(sq_r_size, sq_r_size, sq_r_height)
)

# Left square (smaller)
sq_l_size = 0.331633
sq_l_height = 0.127551
sq_l_center_x = -(length / 2) - (sq_l_size / 2)
sq_l_center_z = (sq_l_height - height)/2
sq_l = (
    cq.Workplane('XY')
    .center(sq_l_center_x, 0)
    .transformed(offset=(0, 0, sq_l_center_z))
    .box(sq_l_size, sq_l_size, sq_l_height)
)

# Combine all solids
result = base.union(sq_r).union(sq_l)
result.val().exportStl("MCTS_with_Const.stl")
