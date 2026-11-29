import cadquery as cq

# Base rectangle dimensions
length = 0.75
width = 0.042
height = 0.0018  # minimal height (about 1/20th of width)

# First square on top of rectangle
sq1_side = 0.021  # about half the width

# Second, smaller square above the first
sq2_side = 0.0192

# Extrude depth
depth = 0.84  # about 20x the width

# Calculate key points
rect_left = 0
rect_right = length
rect_bottom = 0
rect_top = height
rect_center_x = length / 2

# First square bottom left at (rect_center_x, rect_top), bottom right at (rect_right, rect_top)
sq1_bl = (rect_center_x, rect_top)
sq1_br = (rect_right, rect_top)
sq1_tl = (rect_center_x, rect_top + sq1_side)
sq1_tr = (rect_right, rect_top + sq1_side)

# Second square bottom right at sq1_tr, bottom left at (sq1_tr[0] - sq2_side, sq1_tr[1])
sq2_br = sq1_tr
sq2_bl = (sq1_tr[0] - sq2_side, sq1_tr[1])
sq2_tr = (sq2_br[0], sq2_br[1] + sq2_side)
sq2_tl = (sq2_bl[0], sq2_bl[1] + sq2_side)

# Build the profile as a polyline (outline)
# Remove duplicate consecutive points to avoid zero-length edges
profile_pts = [
    (rect_left, rect_bottom),  # bottom left
    (rect_right, rect_bottom),  # bottom right
    (rect_right, rect_top),     # top right of rectangle
    sq1_br,                    # bottom right of 1st square
    sq1_tr,                    # top right of 1st square
    sq2_br,                    # bottom right of 2nd square (identical to sq1_tr, skip)
    sq2_tr,                    # top right of 2nd square
    sq2_tl,                    # top left of 2nd square
    sq2_bl,                    # bottom left of 2nd square
    sq1_tl,                    # top left of 1st square
    sq1_bl,                    # bottom left of 1st square
    (rect_center_x, rect_top), # connect back to square/rect junction (identical to sq1_bl, skip)
    (rect_left, rect_top),     # top left of rectangle
    (rect_left, rect_bottom)   # close profile
]

# Remove consecutive duplicate points
clean_profile_pts = [profile_pts[0]]
for pt in profile_pts[1:]:
    if pt != clean_profile_pts[-1]:
        clean_profile_pts.append(pt)

result = (
    cq.Workplane("XY")
    .polyline(clean_profile_pts)
    .close()
    .extrude(depth)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
