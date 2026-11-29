import cadquery as cq
# Table top dimensions
length = 1.20302
width = 0.55872
top_thickness = 0.020134
# Leg dimensions
leg_size = 0.060403
leg_height = 0.75
# Create table top (centered at origin)
table_top = cq.Workplane("XY").box(length, width, top_thickness)
# Calculate z position of bottom of table top
z_top_bottom = -top_thickness / 2
# Calculate positions for legs (corner positions, referenced from table top center)
leg_offset_x = (length / 2) - (leg_size / 2)
leg_offset_y = (width / 2) - (leg_size / 2)
# Create one leg at a corner
leg = (cq.Workplane("XY")
    .center(leg_offset_x, leg_offset_y)
    .workplane(offset=z_top_bottom - leg_height / 2)
    .rect(leg_size, leg_size)
    .extrude(leg_height))
# Mirror the leg to other three corners
legs = (
    leg.union(
        leg.mirror(mirrorPlane="YZ")
    ).union(
        leg.mirror(mirrorPlane="XZ")
    ).union(
        leg.mirror(mirrorPlane="YZ").mirror(mirrorPlane="XZ")
    )
)
# Combine top and legs
result = table_top.union(legs)
result.val().exportStl("MCTS_with_CoT.stl")