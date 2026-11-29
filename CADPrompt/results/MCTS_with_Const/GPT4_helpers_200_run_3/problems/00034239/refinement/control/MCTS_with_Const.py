import cadquery as cq
length = 1.5
width = 1.2
height = 0.15
large_hole_dia = 0.675
small_hole_dia = 0.1968
edge_offset = 0.033
base = cq.Workplane('XY').box(length, width, height)
left_x = -length/2 + edge_offset + small_hole_dia/2
right_x = length/2 - edge_offset - small_hole_dia/2
result = (
    base
    .faces('>Z').workplane(centerOption="CenterOfMass")
    .center(0, 0)
    .hole(large_hole_dia, height+0.01)
    .pushPoints([(left_x, 0), (right_x, 0)])
    .hole(small_hole_dia, height+0.01)
)
result.val().exportStl("MCTS_with_Const.stl")