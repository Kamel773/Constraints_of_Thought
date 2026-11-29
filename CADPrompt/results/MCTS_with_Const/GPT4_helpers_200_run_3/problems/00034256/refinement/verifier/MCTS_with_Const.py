import cadquery as cq
# Dimensions
base_length = 0.75
base_width = 0.3
wall_thickness = 0.075
base_height = 0.15
upright_height = 0.45 - base_height  # Uprights extend above base
cap_extra = 0.225
cap_length = base_length + 2 * cap_extra  # 1.2
cap_width = wall_thickness  # Thickness of cap

# 1. Make the base block
base = cq.Workplane("XY").box(base_length, base_width, base_height, centered=[True, True, False])

# 2. Make the two uprights (side walls)
upright_size_x = wall_thickness
upright_size_y = base_width
upright_size_z = upright_height
upright_z = base_height  # On top of base
left_x = -0.5 * (base_length - wall_thickness)
right_x = 0.5 * (base_length - wall_thickness)
upright1 = (
    cq.Workplane("XY")
    .transformed(offset=(left_x, 0, upright_z))
    .box(upright_size_x, upright_size_y, upright_size_z, centered=[True, True, False])
)
upright2 = (
    cq.Workplane("XY")
    .transformed(offset=(right_x, 0, upright_z))
    .box(upright_size_x, upright_size_y, upright_size_z, centered=[True, True, False])
)
# 3. Make the cap (closing the top, wider than U by 0.45 units)
cap_x = 0
cap_y = 0
cap_z = base_height + upright_height  # On top of uprights
cap = (
    cq.Workplane("XY")
    .transformed(offset=(cap_x, 0, cap_z))
    .box(cap_length, cap_width, cap_width, centered=[True, True, False])
)
# 4. Union all parts
result = base.union(upright1).union(upright2).union(cap)
result.val().exportStl("MCTS_with_Const.stl")
