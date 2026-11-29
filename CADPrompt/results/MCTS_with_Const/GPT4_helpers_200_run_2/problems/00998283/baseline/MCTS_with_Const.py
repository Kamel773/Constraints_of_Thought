import cadquery as cq
# Trapezium parameters
base = 0.3
_top = 0.225
height = 0.1875
extrude_len = 0.75
# Calculate horizontal offset for top edge
half_base = base / 2
half_top = _top / 2
delta = half_base - half_top
# 2D sketch points, centered at origin
pts = [
    (-half_base, -height/2),
    (half_base, -height/2),
    (half_top, height/2),
    (-half_top, height/2),
]
result = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(extrude_len)
)
# Export to STL
result.val().exportStl("MCTS_with_Const.stl")