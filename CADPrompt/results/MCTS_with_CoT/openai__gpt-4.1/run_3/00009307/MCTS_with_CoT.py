import cadquery as cq

# Tabletop dimensions
length = 1.5
width = 0.32143
thickness = 0.064286

# Leg dimensions
leg_length = 0.064286
leg_width = width
leg_height = 0.47129

# Positioning calculations
leg_offset_from_end = length / 3
leg_y = 0  # Centered
# Z: Tabletop sits at top, legs flush with underside (Z= - (leg_height/2 + thickness/2))
tabletop_z = thickness / 2
leg_z = - (leg_height / 2 + thickness / 2)

# Left leg X position: 1/3 table length from left end
left_leg_x = -length / 2 + leg_offset_from_end + leg_length / 2
# Right leg X position: 1/3 table length from right end
right_leg_x = length / 2 - leg_offset_from_end - leg_length / 2

# Create tabletop
result = cq.Workplane("XY").box(length, width, thickness)

# Create left leg
left_leg = (
    cq.Workplane("XY")
    .box(leg_length, leg_width, leg_height)
    .translate((left_leg_x, leg_y, leg_z))
)

# Create right leg
right_leg = (
    cq.Workplane("XY")
    .box(leg_length, leg_width, leg_height)
    .translate((right_leg_x, leg_y, leg_z))
)

# Fillet radius for legs
fillet_radius = min(leg_length, leg_width) * 0.1

# Fillet bottom outer edges
# Select bottom edges for filleting: edges at Z = -leg_height/2
left_leg = left_leg.edges("<Z and |Y or |X").fillet(fillet_radius)
right_leg = right_leg.edges("<Z and |Y or |X").fillet(fillet_radius)

# Combine all parts
result = result.union(left_leg).union(right_leg)

# Export
result.val().exportStl("MCTS_with_CoT.stl")