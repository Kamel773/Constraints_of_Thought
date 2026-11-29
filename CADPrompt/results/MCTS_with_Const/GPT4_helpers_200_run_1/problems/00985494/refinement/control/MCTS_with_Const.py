import cadquery as cq
base_length = 0.495408
top_length = 0.148743
height = 0.233091
width = 0.744939
dx_base = base_length / 2.0
dx_top = top_length / 2.0
dy = height / 2.0
points = [(-dx_base, -dy), (dx_base, -dy), (dx_top, dy), (-dx_top, dy)]
result = cq.Workplane('XY').polyline(points).close().extrude(width, both=True)
result.val().exportStl('MCTS_with_Const.stl')