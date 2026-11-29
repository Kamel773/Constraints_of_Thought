import cadquery as cq

# Dimensions
outer_dia = 0.078575
inner_dia = 0.058318
height = 0.75
semi_cut_dia = 0.078654

# Step 1: Create solid outer cylinder
result = cq.Workplane("XY").circle(outer_dia/2).extrude(height)

# Step 2: Hollow it out
result = result.faces("<Z").workplane().circle(inner_dia/2).cutThruAll()

# Step 3: Cut semi-circular slot through the middle
# The semi-circle is oriented perpendicular to the cylinder axis, centered in Z
# Position the sketch at cylinder's mid-height
mid_z = height/2
# The cutting semi-cylinder must be wide enough to fully remove half the tube
# Place its center at the tube's axis, but only use half of it (semi-circle)

# Sketch semi-circle profile on YZ plane at mid-height
semi_cut_length = outer_dia * 1.1  # Ensure it passes completely through
semi_cylinder = (
    cq.Workplane("YZ")
    .workplane(offset=mid_z)
    .center(0, 0)
    .moveTo(0, 0)
    .radiusArc((semi_cut_dia/2, 0), semi_cut_dia/2)
    .lineTo(semi_cut_dia/2, -semi_cut_length)
    .lineTo(-semi_cut_dia/2, -semi_cut_length)
    .close()
    .extrude(semi_cut_length, both=True)
)

# Cut the semi-cylinder out of the tube
result = result.cut(semi_cylinder)

# Export
result.val().exportStl("MCTS_with_Const.stl")