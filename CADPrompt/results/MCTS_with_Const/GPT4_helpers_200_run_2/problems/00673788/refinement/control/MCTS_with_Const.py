import cadquery as cq
base_length = 1.5
base_width = 1.5
height = 0.09375
solid = cq.Workplane('XY').rect(base_length, base_width).extrude(height)
corner_x = base_length/2
corner_y = -base_width/2
leg_x = 1.125
leg_y = 1.3125
triangle_pts = [
    (corner_x, corner_y),
    (corner_x - leg_x, corner_y),
    (corner_x, corner_y + leg_y)
]
triangle = (
    cq.Workplane('XY')
    .polyline(triangle_pts)
    .close()
    .extrude(height + 0.01)
)
result = solid.cut(triangle)
result.val().exportStl("MCTS_with_Const.stl")