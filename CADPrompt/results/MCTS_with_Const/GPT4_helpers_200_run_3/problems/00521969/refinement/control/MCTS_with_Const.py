import cadquery as cq
length = 0.74999
width = 0.73843
height = 0.11078
fillet_radius = 0.038
corner_radius = fillet_radius
solid = (
    cq.Workplane('XY')
    .rect(length - 2*corner_radius, width - 2*corner_radius)
    .extrude(height)
    .edges('|Z')
    .fillet(fillet_radius)
)
solid = solid.faces('>Z').edges().fillet(corner_radius)
result = solid
result.val().exportStl("MCTS_with_Const.stl")