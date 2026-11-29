import cadquery as cq

# Tabletop dimensions
length_tabletop = 1.5
width_tabletop = 0.32143
height_tabletop = 0.064286

# Leg dimensions
length_leg = 0.064286
width_leg = 0.32143
height_leg = 0.47129

# Tabletop: create and position so bottom at z=0
# Tabletop is centered on the XY plane, but we'll move it so min_z = 0
# By default, box() is centered, so z goes from -height/2 to +height/2
# We need to translate up by height/2 so min_z=0

tabletop = (
    cq.Workplane("XY")
    .box(length_tabletop, width_tabletop, height_tabletop)
    .translate((0, 0, height_tabletop / 2))
)

# Leg positions: the legs' centers on x are at
# left_leg_x = min_x(tabletop) + (1/3)*length_tabletop
# right_leg_x = max_x(tabletop) - (1/3)*length_tabletop
min_x_tabletop = -length_tabletop / 2
max_x_tabletop = length_tabletop / 2
left_leg_center_x = min_x_tabletop + (1/3) * length_tabletop
right_leg_center_x = max_x_tabletop - (1/3) * length_tabletop

# Center y is always 0 (centered on tabletop),
# top of leg is at z = 0 (bottom of tabletop), so the center_z = -(height_leg / 2)
leg_center_y = 0
leg_center_z = -(height_leg / 2)

# Create and position left leg
left_leg = (
    cq.Workplane("XY")
    .box(length_leg, width_leg, height_leg)
    .translate((left_leg_center_x, leg_center_y, leg_center_z))
)

# Create and position right leg
right_leg = (
    cq.Workplane("XY")
    .box(length_leg, width_leg, height_leg)
    .translate((right_leg_center_x, leg_center_y, leg_center_z))
)

# Combine all parts
assembly = tabletop.union(left_leg).union(right_leg)

# Export as STL
assembly.val().exportStl("Const.stl")