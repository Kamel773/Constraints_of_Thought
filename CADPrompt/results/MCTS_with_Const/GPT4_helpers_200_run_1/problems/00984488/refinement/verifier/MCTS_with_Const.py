import cadquery as cq
sq_side = 0.86802
extrude_height = 0.152284
# Create 2D sketch: square + semicircle on top edge
wp = cq.Workplane('XY')
# Start at lower left
sk = (
    wp.moveTo(-sq_side/2, -sq_side/2)
    .lineTo(sq_side/2, -sq_side/2)              # bottom edge
    .lineTo(sq_side/2, sq_side/2)               # right edge
    .threePointArc((0, sq_side), (-sq_side/2, sq_side/2))  # semicircle on top
    .lineTo(-sq_side/2, -sq_side/2)             # left edge
    .close()
)
result = sk.extrude(extrude_height)
result.val().exportStl("MCTS_with_Const.stl")
