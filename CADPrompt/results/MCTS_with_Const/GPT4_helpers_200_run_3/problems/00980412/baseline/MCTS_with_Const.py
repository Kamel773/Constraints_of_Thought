import cadquery as cq
base = 0.037173
height = 0.759401
thickness = 0.015931
outer_pts = [(0,0), (base,0), (0,height)]
inner_offset = base * 0.20
if inner_offset > 0.015:
    inner_offset = 0.015
outer = cq.Workplane('XY').polyline(outer_pts).close().extrude(thickness)
inner = cq.Workplane('XY').polyline(outer_pts).close().offset2D(-inner_offset).extrude(thickness)
result = outer.cut(inner)
result.val().exportStl("MCTS_with_Const.stl")