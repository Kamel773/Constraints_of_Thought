import cadquery as cq

base_width = 0.767871
top_width = 1.04978
height = 0.576632
length = 0.012814

h2 = height / 2
bw2 = base_width / 2
tw2 = top_width / 2
profile_pts = [
    (-bw2, -h2),
    (bw2, -h2),
    (tw2, h2),
    (-tw2, h2)
]

result = cq.Workplane("XY").polyline(profile_pts).close().extrude(length / 2, both=True)

result.val().exportStl("MCTS_with_Const.stl")
