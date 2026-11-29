import cadquery as cq
# Tabletop dimensions
table_length = 1.5
table_width = 0.32143
table_thickness = 0.064286
# Leg dimensions
leg_length = 0.064286
leg_width = table_width
leg_height = 0.47129
# Leg positions (1/3 from each end)
leg_offset_from_end = table_length / 3
# Tabletop base is at Z=0, legs start at Z=0, tabletop sits on top
# Start with tabletop, centered at origin
result = cq.Workplane("XY").box(table_length, table_width, table_thickness, centered=(True, True, False))
# Left leg center X coordinate
left_leg_center_x = -table_length/2 + leg_offset_from_end
# Right leg center X coordinate
right_leg_center_x = table_length/2 - leg_offset_from_end
# Both legs are centered in Y
leg_center_y = 0
# Legs start at Z=0 (bottom face), extend up to leg_height, tabletop sits on top
# Left leg
result = result.union(
    cq.Workplane("XY")
    .transformed(offset=(left_leg_center_x, leg_center_y, 0))
    .box(leg_length, leg_width, leg_height, centered=(True, True, False))
)
# Right leg
result = result.union(
    cq.Workplane("XY")
    .transformed(offset=(right_leg_center_x, leg_center_y, 0))
    .box(leg_length, leg_width, leg_height, centered=(True, True, False))
)
# The desk is now a single fused solid
result.val().exportStl("MCTS_with_Const.stl")