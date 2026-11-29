import cadquery as cq

d_rect_length = 0.525
d_rect_width = 0.75
d_rect_height = 0.1125
d_trap_long_base = d_rect_length
d_trap_short_base = 0.3
d_trap_height = d_rect_height
extrude_depth = d_rect_width

base = cq.Workplane("XY").box(d_rect_length, d_rect_width, d_rect_height)

# Define points for the trapezoid (extruded along Z)
# The trapezoid will be placed on top of the box (at +Z)
short_half = d_trap_short_base / 2
long_half = d_trap_long_base / 2

# Center coordinates
x_center = 0
y_center = 0
z_top = d_rect_height / 2

# The short base is on one side (front), the long base is on the other (back)
trap_profile = (
    cq.Workplane("XZ").transformed(offset=(0, d_rect_width/2, z_top))
    .moveTo(-short_half, 0)
    .lineTo(short_half, 0)
    .lineTo(long_half, d_trap_height)
    .lineTo(-long_half, d_trap_height)
    .close()
)
trap_solid = trap_profile.extrude(-extrude_depth)
result = base.union(trap_solid)

result.val().exportStl("MCTS_with_Const.stl")
