import cadquery as cq

# Tabletop dimensions
length = 1.5
width = 0.32143
thickness = 0.064286

# Leg dimensions
leg_length = 0.064286
leg_width = width  # same as tabletop width
leg_height = 0.47129

# Tabletop (surface)
tabletop = (
    cq.Workplane("XY")
    .box(length, width, thickness)
    .translate((0, 0, leg_height + thickness / 2))
)

# Leg positions: 1/3 of the table's length from each end
leg_offset_x = (length / 2) - (length / 3)
leg_z = leg_height / 2

# Left leg
left_leg = (
    cq.Workplane("XY")
    .box(leg_length, leg_width, leg_height)
    .translate((-leg_offset_x, 0, leg_z))
)

# Right leg
right_leg = (
    cq.Workplane("XY")
    .box(leg_length, leg_width, leg_height)
    .translate((leg_offset_x, 0, leg_z))
)

# Combine all parts
desk = tabletop.union(left_leg).union(right_leg)

desk.val().exportStl("CoT_RS.stl")
