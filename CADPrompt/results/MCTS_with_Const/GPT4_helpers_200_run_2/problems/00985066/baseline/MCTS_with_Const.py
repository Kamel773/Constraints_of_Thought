import cadquery as cq
col_length = 0.05
col_width = 0.35
horiz_length = 1.175
horiz_width = 0.35
col_height = 0.725
horiz_height = 0.025
half_horiz = horiz_length / 2
half_col = col_width / 2
half_horiz_w = horiz_width / 2
pts = [
    (-half_horiz, -half_col),
    (-half_horiz + col_length, -half_col),
    (-half_horiz + col_length, half_col),
    (-half_horiz, half_col),
    (-half_horiz, half_horiz_w),
    (half_horiz, half_horiz_w),
    (half_horiz, half_col),
    (half_horiz - col_length, half_col),
    (half_horiz - col_length, -half_col),
    (half_horiz, -half_col),
    (half_horiz, -half_horiz_w),
    (-half_horiz, -half_horiz_w),
    (-half_horiz, -half_col)
]
# Fix: Remove consecutive duplicate points and ensure no zero-length edges
# The problem is that at (-half_horiz, half_col) to (-half_horiz, half_horiz_w) and at (half_horiz, half_col) to (half_horiz, half_horiz_w), these could potentially be the same point if horiz_width == col_width.
# However, with the given values, half_col = 0.175, half_horiz_w = 0.175, so these are identical, causing zero-length edges.
# Let's filter the point list to remove consecutive duplicates
filtered_pts = []
for pt in pts:
    if not filtered_pts or pt != filtered_pts[-1]:
        filtered_pts.append(pt)
wp = cq.Workplane("XY").polyline(filtered_pts).close()
base = wp.extrude(horiz_height)
left_col = (
    cq.Workplane("XY")
    .rect(col_length, col_width)
    .translate((-(half_horiz - col_length/2), 0, 0))
    .extrude(col_height)
)
right_col = (
    cq.Workplane("XY")
    .rect(col_length, col_width)
    .translate(((half_horiz - col_length/2), 0, 0))
    .extrude(col_height)
)
columns = left_col.union(right_col)
columns = columns.cut(
    cq.Workplane("XY").rect(col_length, col_width).translate((-(half_horiz - col_length/2), 0, horiz_height/2)).extrude(horiz_height)
)
columns = columns.cut(
    cq.Workplane("XY").rect(col_length, col_width).translate(((half_horiz - col_length/2), 0, horiz_height/2)).extrude(horiz_height)
)
result = base.union(columns)
result.val().exportStl("MCTS_with_Const.stl")