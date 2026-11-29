import cadquery as cq

# Dimensions
outer_dia = 0.078575
inner_dia = 0.058318
height = 0.75
semi_cut_dia = 0.078654

# Step 1: Create hollow cylinder
tube = (
    cq.Workplane("XY")
    .circle(outer_dia/2)
    .circle(inner_dia/2)
    .extrude(height)
)

# Step 2: Cut semi-circular (semi-cylinder) shape from the middle
# The semi-cylinder is centered at the tube axis, perpendicular to the tube
# The flat face of the semi-cylinder coincides with the tube axis (Y=0)
# The cut is along the Y direction, so extrude wide enough to pass through.

semi_cyl_length = outer_dia * 1.5  # Ensure it fully cuts through

# Build the semi-cylinder: draw a semicircle on the XZ plane, extrude in Y
semi_cut = (
    cq.Workplane("XZ")
    .workplane(offset=height/2)
    .moveTo(0, 0)
    .radiusArc((semi_cut_dia/2, 0), semi_cut_dia/2)
    .lineTo(semi_cut_dia/2, -semi_cyl_length/2)
    .lineTo(-semi_cut_dia/2, -semi_cyl_length/2)
    .close()
    .extrude(semi_cyl_length, both=True)
)

# Cut the semi-cylinder out of the tube
result = tube.cut(semi_cut)

# Export result
result.val().exportStl("MCTS_with_Const.stl")
