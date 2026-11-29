import cadquery as cq
base_length = 0.676776
base_y = 0.0
thickness = 0.75
width = 0.20312
translate_x = -0.349931
x0 = 0
base1 = 0.22 * base_length
base2 = 0.39 * base_length
base3 = 0.39 * base_length
x1 = x0 + base1 * 0.5
x2 = x0 + base1
x3 = x2 + base2 * 0.5
x4 = x2 + base2
x5 = x4 + base3 * 0.5
x6 = base_length
y0 = base_y
y1 = 0.102138
y2 = 0.059507
y3 = 0.135891
y4 = 0.05773
y5 = 0.089704
points = [
    (x0, y0),
    (x1, y1),
    (x2, y2),
    (x3, y3),
    (x4, y4),
    (x5, y5),
    (x6, base_y)
]
mountain_profile = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)
e3d = mountain_profile.extrude(thickness)
e3d = e3d.translate((translate_x, 0, 0))
e3d.val().exportStl("MCTS_with_CoT.stl")