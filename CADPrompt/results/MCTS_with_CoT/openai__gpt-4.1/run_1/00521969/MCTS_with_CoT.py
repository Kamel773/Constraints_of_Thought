import cadquery as cq
length = 0.74999
width = 0.73843
height = 0.11078
corner_radius = 0.038
vertical_fillet_radius = 0.038
profile = (
    cq.Workplane('XY')
    .rect(length, width)
)
solid = profile.extrude(height)
solid = solid.edges('|Z and >Y').fillet(corner_radius)
final = solid.edges('|Z').fillet(vertical_fillet_radius)
final.val().exportStl('MCTS_with_CoT.stl')