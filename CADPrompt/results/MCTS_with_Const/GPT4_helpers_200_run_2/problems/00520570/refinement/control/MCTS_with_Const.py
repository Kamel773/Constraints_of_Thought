import cadquery as cq

base_width = 0.767871
top_width = 1.04978
height = 0.576632
length = 0.012814

hb = base_width / 2
ht = top_width / 2
h = height / 2

points = [
    (-hb, -h),
    (hb, -h),
    (ht, h),
    (-ht, h)
]

result = cq.Workplane("XY").polyline(points).close().extrude(length, both=True)

result.val().exportStl("MCTS_with_Const.stl")
