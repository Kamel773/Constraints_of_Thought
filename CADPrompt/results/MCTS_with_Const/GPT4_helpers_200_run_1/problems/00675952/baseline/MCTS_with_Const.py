import cadquery as cq
base_length = 1.49593
top_length = 0.910569
height = 0.382114
x_shift = 0.026423
extrude_width = 0.589754
base_y = -height / 2
top_y = height / 2
base_half = base_length / 2
top_half = top_length / 2
p1 = (x_shift - base_half, base_y)
p2 = (x_shift + base_half, base_y)
p3 = (x_shift + top_half, top_y)
p4 = (x_shift - top_half, top_y)
result = cq.Workplane('XY').polyline([p1, p2, p3, p4, p1]).close().extrude(extrude_width)
edges = result.faces('<Z').wires().val().Edges()
p_base = [e for e in edges if abs(e.Vertices()[0].Y - base_y) < 1e-06 and abs(e.Vertices()[1].Y - base_y) < 1e-06]
base_edge_len = p_base[0].Length() if p_base else None
result.val().exportStl('MCTS_with_Const.stl')