import cadquery as cq
length = 0.74999
width = 0.73843
corner_radius = 0.038
height = 0.11078
fillet_radius = 0.038
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
    .edges('|Z and not(<Z or >Z)')
    .fillet(corner_radius)
    .edges('>Z')
    .fillet(fillet_radius)
)
result.val().exportStl('MCTS_with_Const.stl')