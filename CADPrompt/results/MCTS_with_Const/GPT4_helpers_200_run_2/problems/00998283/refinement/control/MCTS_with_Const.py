import cadquery as cq
base = 0.3
_top = 0.225
height = 0.1875
extrude_len = 0.75
half_base = base / 2
half_top = _top / 2
pts = [
    (-half_base, -height/2),
    (half_base, -height/2),
    (half_top, height/2),
    (-half_top, height/2)
]
result = cq.Workplane("XY").polyline(pts).close().extrude(extrude_len)
result.val().exportStl("MCTS_with_Const.stl")