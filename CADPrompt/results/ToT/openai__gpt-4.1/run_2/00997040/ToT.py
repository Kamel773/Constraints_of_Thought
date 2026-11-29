import cadquery as cq

# Parameters
g_length = 0.75           # Rectangle length
rect_width = 0.042        # Rectangle width
rect_height = 0.0018      # Thin rectangle height
square1_side = 0.021      # First square side (~half of width)
square2_side = 0.0192     # Second square side (slightly smaller)
ext_depth = rect_width * 20  # Extrusion depth (0.84)

# Base rectangle (thin horizontal at y=0)
rect_x0 = 0
rect_y0 = 0
rect_x1 = g_length
rect_y1 = rect_height

# First square
# Align its bottom right with top right corner of rectangle
sq1_br_x = rect_x1
sq1_br_y = rect_y1
sq1_bl_x = rect_x0 + g_length/2
sq1_bl_y = rect_y1
sq1_tr_x = sq1_br_x
sq1_tr_y = sq1_br_y + square1_side
sq1_tl_x = sq1_bl_x
sq1_tl_y = sq1_bl_y + square1_side

# Second square
# Bottom right corner aligns with top right of first square
sq2_br_x = sq1_tr_x
sq2_br_y = sq1_tr_y
sq2_tl_x = sq2_br_x - square2_side
sq2_tl_y = sq2_br_y + square2_side
sq2_bl_x = sq2_br_x - square2_side
sq2_bl_y = sq2_br_y
sq2_tr_x = sq2_br_x
sq2_tr_y = sq2_br_y + square2_side

# Create the profile wire by points, starting from bottom-left of rectangle, going
# clockwise through all corners, including the squares, then closing the shape
points = [
    (rect_x0, rect_y0),                        # Bottom-left of rectangle
    (rect_x1, rect_y0),                        # Bottom-right of rectangle
    (rect_x1, rect_y1),                        # Top-right of rectangle (== sq1_br)
    (sq1_bl_x, sq1_bl_y),                      # Bottom-left of square1
    (sq1_tl_x, sq1_tl_y),                      # Top-left of square1
    (sq1_tr_x, sq1_tr_y),                      # Top-right of square1 (== sq2_br)
    (sq2_tr_x, sq2_tr_y),                      # Top-right of square2
    (sq2_tl_x, sq2_tl_y),                      # Top-left of square2
    (sq2_bl_x, sq2_bl_y),                      # Bottom-left of square2
    (sq1_tl_x, sq1_tl_y),                      # Back to top-left of square1
    (sq1_bl_x, sq1_bl_y),                      # Back to bottom-left of square1
    (rect_x0, rect_y1),                        # Top-left of rectangle
    (rect_x0, rect_y0)                         # Close
]

# Remove duplicate points in sequence
from itertools import groupby
profile_pts = [pt for pt, _ in groupby(points)]

# Build the shape
model = (
    cq.Workplane("XY")
    .polyline(profile_pts)
    .close()
    .extrude(ext_depth)
)

# Export to STL
model.val().exportStl("ToT.stl")