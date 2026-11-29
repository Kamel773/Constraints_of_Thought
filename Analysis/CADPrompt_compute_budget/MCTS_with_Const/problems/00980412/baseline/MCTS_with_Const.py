import cadquery as cq
base = 0.037173
height = 0.759401
thickness = 0.015931
outer_pts = [(0, 0), (base, 0), (0, height)]
inner_offset = 0.003
triangle = (
    cq.Workplane('XY')
    .polyline(outer_pts)
    .close()
    .offset2D(-inner_offset)
    .wires()
    .toPending()
    .extrude(thickness)
)
result = triangle
result.val().exportStl("MCTS_with_Const.stl")