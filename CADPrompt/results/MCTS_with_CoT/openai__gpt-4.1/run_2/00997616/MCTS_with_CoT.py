import cadquery as cq

rect_w = 1.30586
rect_h = 0.616516
tri_h = 1.25576 - rect_h
cut_tri_base = 0.019678
cut_tri_height = 0.101205
extrude_thick = 0.023051

wp = cq.Workplane("XY")

p0 = (0, 0)
p1 = (rect_w, 0)
p2 = (rect_w, rect_h)
p3 = (0, rect_h)
top_mid_x = rect_w / 2
tri_tip = (top_mid_x, rect_h + tri_h)

polygon = [
    (0, 0),
    (rect_w, 0),
    (rect_w, rect_h),
    (top_mid_x, rect_h + tri_h),
    (0, rect_h)
]

# Sketch and extrude profile
profile_2d = wp.polyline(polygon).close()
profile_3d = profile_2d.extrude(extrude_thick)

# Cut out small triangle from bottom-left
cut_tri1 = [
    (0, 0),
    (cut_tri_base, 0),
    (0, cut_tri_height)
]
cut1 = cq.Workplane("XY").polyline(cut_tri1).close().extrude(extrude_thick + 1)
result = profile_3d.cut(cut1)

# Cut out small triangle from bottom-right
cut_tri2 = [
    (rect_w, 0),
    (rect_w - cut_tri_base, 0),
    (rect_w, cut_tri_height)
]
cut2 = cq.Workplane("XY").polyline(cut_tri2).close().extrude(extrude_thick + 1)
result = result.cut(cut2)

# Rotate -90 deg about Z
result = result.rotate((0, 0, 0), (0, 0, 1), -90)

bbox = result.val().BoundingBox()
x_c = (bbox.xmin + bbox.xmax) / 2
y_c = (bbox.ymin + bbox.ymax) / 2
dx = 0.605354 - x_c
dy = -0.75 - y_c
result = result.translate((dx, dy, 0))

result.val().exportStl("MCTS_with_CoT.stl")