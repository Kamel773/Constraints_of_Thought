import cadquery as cq
sq_side = 0.86802
extrude_height = 0.152284
# Draw the square
wp = cq.Workplane('XY')
wp = wp.rect(sq_side, sq_side)
# Draw the semicircle attached to the top of the square
circle_center_y = sq_side / 2  # Top edge of square
# To ensure arc is possible, construct the semicircle with threePointArc
semi_circle = (
    cq.Workplane('XY')
    .moveTo(-sq_side/2, circle_center_y)
    .threePointArc((0, circle_center_y + sq_side/2), (sq_side/2, circle_center_y))
    .lineTo(sq_side/2, -sq_side/2)
    .lineTo(-sq_side/2, -sq_side/2)
    .close()
)
# Combine square and semicircle by using the profile from semi_circle only
profile = semi_circle
# Extrude to create the 3D solid
result = profile.extrude(extrude_height)
result.val().exportStl("MCTS_with_Const.stl")