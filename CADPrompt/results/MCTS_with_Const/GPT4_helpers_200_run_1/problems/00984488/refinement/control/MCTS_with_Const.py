import cadquery as cq
sq_side = 0.86802
extrude_height = 0.152284
wp = cq.Workplane('XY')
# Start at lower-left corner of the square
profile = (
    wp.moveTo(-sq_side/2, -sq_side/2)
    .lineTo(sq_side/2, -sq_side/2)
    .lineTo(sq_side/2, sq_side/2)
    # Draw semicircle from top right to top left
    .threePointArc((0, sq_side/2 + sq_side/2), (-sq_side/2, sq_side/2))
    .lineTo(-sq_side/2, -sq_side/2)
    .close()
)
result = profile.extrude(extrude_height)
result.val().exportStl("MCTS_with_Const.stl")
