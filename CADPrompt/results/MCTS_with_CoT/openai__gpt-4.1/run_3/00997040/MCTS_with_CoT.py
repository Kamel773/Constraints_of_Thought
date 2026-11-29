import cadquery as cq

rect_length = 0.75
rect_height = 0.0018
rect_width = 0.042
extrude_depth = rect_width * 20

square1_side = 0.021
square2_side = 0.0192

rect_bl = (0.0, 0.0)
rect_br = (rect_length, 0.0)
rect_tr = (rect_length, rect_height)
rect_tl = (0.0, rect_height)

center_x = rect_length / 2.0
sq1_bl = (center_x, rect_height)
sq1_br = (rect_length, rect_height)
sq1_tr = (rect_length, rect_height + square1_side)
sq1_tl = (center_x, rect_height + square1_side)

sq2_br = sq1_tr
sq2_bl = (sq2_br[0] - square2_side, sq2_br[1])
sq2_tl = (sq2_bl[0], sq2_bl[1] + square2_side)
sq2_tr = (sq2_br[0], sq2_br[1] + square2_side)

points = [
    rect_bl,
    rect_br,
    rect_tr,
    sq1_br,
    sq1_tr,
    sq2_tr,
    sq2_tl,
    sq2_bl,
    sq1_tl,
    sq1_bl,
    rect_tl
]

# Remove consecutive duplicate points, as polyline cannot create zero-length edges.
filtered_points = [points[0]]
for pt in points[1:]:
    if pt != filtered_points[-1]:
        filtered_points.append(pt)

result = (
    cq.Workplane("XY")
    .polyline(filtered_points)
    .close()
    .extrude(extrude_depth)
)

result.val().exportStl("MCTS_with_CoT.stl")