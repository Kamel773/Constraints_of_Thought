import cadquery as cq

square_size = 1.5
extrude_height = 0.09375
triangle_base = 1.125
triangle_height = 1.3125

result = cq.Workplane("XY").rect(square_size, square_size).extrude(extrude_height)

triangle_pts = [
    (square_size, 0),
    (square_size - triangle_base, 0),
    (square_size, triangle_height)
]

triangle_cut = (
    cq.Workplane("XY")
    .polyline(triangle_pts)
    .close()
    .extrude(extrude_height + 0.01)
)

result = result.cut(triangle_cut)

result.val().exportStl("MCTS_with_Const.stl")
