import cadquery as cq

# Dimensions
top_length = 1.05974
top_width = 0.362338
top_depth = 0.362338

inner_length = 0.954546
inner_width = 0.261039
inner_depth = 0.314632

leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632

rod_diameter = 0.108522
rod_length = top_length - 2 * (leg_length / 2)
rod_height_offset = 0.04  # Slight gap from very bottom of legs

# Start with the tabletop (solid)
workbench = cq.Workplane("XY").box(top_length, top_width, top_depth, centered=[True, True, False])

# Cut out the center to hollow the inside
offset_x = (top_length - inner_length) / 2
offset_y = (top_width - inner_width) / 2
workbench = (
    workbench.faces("<Z").workplane(origin=(0, 0, 0))
    .center(0, 0)
    .rect(inner_length, inner_width)
    .cutBlind(-inner_depth)
)

# Legs positions (left and right, centered front-to-back)
leg_y = 0  # Centered along width
top_z = 0  # Tabletop starts at z=0
leg_z = top_depth  # Legs attach to bottom of tabletop
leg_x_offset = (top_length / 2) - (leg_length / 2)

# Left leg
left_leg = (
    cq.Workplane("XY")
    .transformed(offset=(-leg_x_offset, leg_y, leg_z))
    .box(leg_length, leg_width, leg_height, centered=[True, True, False])
)
# Right leg
right_leg = (
    cq.Workplane("XY")
    .transformed(offset=(leg_x_offset, leg_y, leg_z))
    .box(leg_length, leg_width, leg_height, centered=[True, True, False])
)

# Add legs to workbench
workbench = workbench.union(left_leg).union(right_leg)

# Rod position (connects near the bottom of both legs)
rod_z = top_depth + leg_height - rod_diameter/2 - rod_height_offset
rod_x1 = -leg_x_offset
rod_x2 = leg_x_offset
rod_y = 0

rod = (
    cq.Workplane("XY")
    .transformed(offset=(0, rod_y, rod_z))
    .cylinder(height=rod_length, radius=rod_diameter/2, centered=[True, True, False])
    .rotate((0,0,0), (0,1,0), 90)
)

# Add rod to workbench
workbench = workbench.union(rod)

# Export as STL
workbench.val().exportStl("ToT.stl")