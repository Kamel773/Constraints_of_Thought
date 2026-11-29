import cadquery as cq

u_height = 0.475
col_width = 0.416667
bar_width = 0.083333
leg_height = 0.475
leg_spacing = 0.083333
total_width = col_width * 2 + leg_spacing

# Build left leg
left_leg = (
    cq.Workplane('XY')
    .moveTo(-total_width / 2 + col_width / 2, 0)
    .rect(col_width, leg_height)
    .extrude(bar_width)
)

# Build right leg
right_leg = (
    cq.Workplane('XY')
    .moveTo(total_width / 2 - col_width / 2, 0)
    .rect(col_width, leg_height)
    .extrude(bar_width)
)

# Build bar
bar = (
    cq.Workplane('XY')
    .moveTo(0, leg_height - col_width / 2)
    .rect(total_width, bar_width)
    .extrude(bar_width)
)

# Combine all parts using union
result = left_leg.union(right_leg).union(bar)

# Add hole
hole_center = (0, leg_height - bar_width / 2, bar_width / 2)
result = result.faces('>Z').workplane(origin=hole_center).hole(0.1375)

# Export
result.val().exportStl('CoV.stl')