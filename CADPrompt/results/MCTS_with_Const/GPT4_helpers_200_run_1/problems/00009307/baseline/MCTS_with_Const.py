import cadquery as cq

# Tabletop dimensions
table_length = 1.5
table_width = 0.32143
table_thickness = 0.064286

# Leg dimensions
leg_length = 0.064286
leg_width = 0.32143
leg_height = 0.47129

# Tabletop position: bottom at Z=0
# Legs positioned approx 1/3 from each end
leg_offset_from_end = table_length / 3

# Create tabletop
result = cq.Workplane("XY").box(table_length, table_width, table_thickness, combine=True)

# Leg Z position: legs start at bottom of tabletop
leg_z = -0.5 * table_thickness - 0.5 * leg_height

# Leg X positions
left_leg_x = -0.5 * table_length + leg_offset_from_end
right_leg_x = 0.5 * table_length - leg_offset_from_end

# Both legs are centered on Y axis
leg_y = 0

# Left leg
result = result.union(
    cq.Workplane("XY").transformed(offset=(left_leg_x, leg_y, leg_z)).box(leg_length, leg_width, leg_height, combine=False)
)

# Right leg
result = result.union(
    cq.Workplane("XY").transformed(offset=(right_leg_x, leg_y, leg_z)).box(leg_length, leg_width, leg_height, combine=False)
)

result.val().exportStl("MCTS_with_Const.stl")