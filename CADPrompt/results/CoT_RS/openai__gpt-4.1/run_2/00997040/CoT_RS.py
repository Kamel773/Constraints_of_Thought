import cadquery as cq

# Dimensions
rect_length = 0.75
rect_height = 0.0018  # 1/20th of width
rect_width = 0.042

sq1_side = 0.021  # Half the width
sq2_side = 0.0192  # Slightly smaller
extrude_depth = 0.84  # 20x width

# Calculate important X positions
rect_x0 = 0  # left edge of rectangle
rect_x1 = rect_length  # right edge
rect_y0 = 0  # bottom of rectangle
rect_y1 = rect_height  # top of rectangle
rect_center_x = rect_length / 2

# Square 1 (bottom left at vertical center, bottom right at top right)
sq1_bl = (rect_center_x, rect_y1)  # bottom left
sq1_br = (rect_x1, rect_y1)  # bottom right
sq1_tr = (rect_x1, rect_y1 + sq1_side)  # top right
sq1_tl = (rect_center_x, rect_y1 + sq1_side)  # top left

# Square 2 (bottom left at left of sq1_tr, bottom right at sq1_tr)
sq2_bl = (sq1_tr[0] - sq2_side, sq1_tr[1])  # bottom left
sq2_br = sq1_tr  # bottom right
sq2_tr = (sq2_br[0], sq2_br[1] + sq2_side)  # top right
sq2_tl = (sq2_bl[0], sq2_bl[1] + sq2_side)  # top left

# Points of the closed profile (starting from bottom left, CCW)
points = [
    (rect_x0, rect_y0),  # rectangle bottom left
    (rect_x1, rect_y0),  # rectangle bottom right
    (rect_x1, rect_y1),  # rectangle top right
    sq1_br,
    sq1_tr,
    sq2_br,
    sq2_tr,
    sq2_tl,
    sq2_bl,
    sq1_tl,
    sq1_bl,
    (rect_center_x, rect_y1),
    (rect_x0, rect_y1),  # rectangle top left
]

# Remove adjacent duplicate points, which can cause BRep_API: command not done
filtered_points = [points[0]]
for pt in points[1:]:
    if pt != filtered_points[-1]:
        filtered_points.append(pt)

# Ensure at least three unique points to form a closed polyline, and that all points are 2-tuples of floats
filtered_points = [tuple(map(float, pt)) for pt in filtered_points]

result = (
    cq.Workplane("XY")
    .polyline(filtered_points)
    .close()
    .extrude(extrude_depth)
)

result.val().exportStl("CoT_RS.stl")
