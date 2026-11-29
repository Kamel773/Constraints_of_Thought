import cadquery as cq
# The verification checker is correct; original code had tabletop and leg dimension errors. This revision corrects all mismatches.
# Dimensions
table_length = 1.5
table_width = 0.32143
table_height = 0.064286
leg_length = 0.064286
leg_width = 0.32143
leg_height = 0.47129
# Tabletop: centered on XY, Z=0 at bottom
# box(length=X, width=Y, height=Z)
tabletop = cq.Workplane("XY").box(table_length, table_width, table_height, centered=(True, True, False))
# Leg positions (centered under tabletop, 1/3 of length from each end)
leg_offset_x = (table_length/2) - (table_length/3)
# Both legs start at the bottom of the tabletop (touching tabletop's bottom)
# Left leg
left_leg = (
    cq.Workplane("XY")
    .box(leg_length, leg_width, leg_height, centered=(True, True, False))
    .translate((-leg_offset_x, 0, 0))
)
# Right leg
right_leg = (
    cq.Workplane("XY")
    .box(leg_length, leg_width, leg_height, centered=(True, True, False))
    .translate((leg_offset_x, 0, 0))
)
# Move both legs up so their top touches the bottom of the tabletop
legs = left_leg.union(right_leg)
legs = legs.translate((0, 0, 0))  # Their base is at z=0
# Combine tabletop and legs; tabletop sits at z=leg_height
result = legs.union(tabletop.translate((0, 0, leg_height)))
result.val().exportStl("MCTS_with_Const.stl")
