import cadquery as cq
base_length = 1.49593
top_length = 0.910569
height = 0.382114
x_shift = 0.026423
extrude_width = 0.589754
base_y = -height/2
top_y = height/2
p1 = (x_shift - base_length/2, base_y)
p2 = (x_shift + base_length/2, base_y)
p3 = (x_shift + top_length/2, top_y)
p4 = (x_shift - top_length/2, top_y)
result = (
    cq.Workplane('XY')
    .polyline([p1, p2, p3, p4, p1])
    .close()
    .extrude(extrude_width)
)
result.val().exportStl('MCTS_with_Const.stl')