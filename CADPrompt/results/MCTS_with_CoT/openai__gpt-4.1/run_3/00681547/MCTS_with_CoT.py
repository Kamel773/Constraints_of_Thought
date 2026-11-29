import cadquery as cq

length = 0.043025
width = 0.985934
extrude_height = 1.39258
cut_width = (width - 0.563939) / 2
remaining_top_length = length - 1.19693

x0 = -length / 2
x1 = x0 + cut_width
x2 = x1 + remaining_top_length
x3 = x0 + length

y0 = -width / 2
y1 = width / 2

pts = [
    (x0, y0),
    (x0, y1),
    (x1, y1),
    (x2, y1),
    (x3, y1),
    (x3, y0),
    (x0, y0)
]

result = (
    cq.Workplane("XY")
    .polyline(pts[:-1]).close()
    .extrude(extrude_height)
)

result.val().exportStl("MCTS_with_CoT.stl")