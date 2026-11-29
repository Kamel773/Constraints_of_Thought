import cadquery as cq
# Base rectangle dimensions
length = 0.345
width = 0.0024
base_height = 0.001  # Very small extrusion thickness
# Rod dimensions
rod_x = 0.00375  # width along X
rod_z = 0.75     # height (vertical, along Z)
rod_y = 0.0075   # depth (along Y)
# Create base
base = cq.Workplane('XY').box(length, width, base_height)
# Determine corner position for rod (place at min X, min Y corner, on top of base)
rod_x_pos = -length/2 + rod_x/2
rod_y_pos = -width/2 + rod_y/2
rod_z_pos = base_height/2 + rod_z/2
# Add rod
result = base.union(
    cq.Workplane('XY')
    .transformed(offset=(rod_x_pos, rod_y_pos, rod_z_pos))
    .box(rod_x, rod_y, rod_z)
)
result.val().exportStl("MCTS_with_Const.stl")