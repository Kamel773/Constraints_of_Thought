import cadquery as cq

base_width = 0.767871
top_width = 1.04978
height = 0.576632
length = 0.012814

bw2 = base_width / 2
tw2 = top_width / 2
hh = height / 2

pts = [(-bw2, -hh), (bw2, -hh), (tw2, hh), (-tw2, hh)]

result = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(length)
)

result.val().exportStl("MCTS_with_CoT.stl")