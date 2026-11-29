import cadquery as cq

# Dimensions
rect_length = 0.75          # Length of rectangle
rect_width = 0.042          # Width of rectangle
rect_height = 0.0018        # Height of thin rectangle
square1_side = 0.021        # Side of first square (~half the rectangle width)
square2_side = 0.0192       # Side of second, smaller square
extrude_depth = 0.84        # Extrude depth (20x rectangle width)

# Calculate important X positions
rect_x0 = 0                 # Left side of rectangle
rect_x1 = rect_length       # Right side of rectangle
rect_y0 = 0                 # Bottom of rectangle
rect_y1 = rect_height       # Top of rectangle
rect_center_x = rect_length / 2

# First square: bottom left at (rect_center_x, rect_y1), bottom right at (rect_x1, rect_y1)
sq1_bl_x = rect_center_x
sq1_bl_y = rect_y1
sq1_br_x = rect_x1
sq1_br_y = rect_y1
sq1_tl_x = rect_center_x
sq1_tl_y = rect_y1 + square1_side
sq1_tr_x = rect_x1
sq1_tr_y = rect_y1 + square1_side

# Second square: bottom right at (rect_x1, rect_y1 + square1_side)
sq2_br_x = rect_x1
sq2_br_y = rect_y1 + square1_side
sq2_bl_x = sq2_br_x - square2_side
sq2_bl_y = sq2_br_y
sq2_tr_x = sq2_br_x
sq2_tr_y = sq2_br_y + square2_side
sq2_tl_x = sq2_bl_x
sq2_tl_y = sq2_bl_y + square2_side

# Construct the profile as a closed polyline
# The bug in the previous version is due to some duplicate consecutive points, 
# which can create zero-length edges that OCC cannot handle. 
# Remove points that repeat immediately and ensure the profile does not revisit the same location consecutively.
profile_pts = [
    (rect_x0, rect_y0),                           # 0: Bottom left of rectangle
    (rect_x1, rect_y0),                           # 1: Bottom right of rectangle
    (rect_x1, rect_y1),                           # 2: Top right of rectangle
    (sq1_tr_x, sq1_tr_y),                         # 4: Top right of square 1
    (sq2_tr_x, sq2_tr_y),                         # 6: Top right of square 2
    (sq2_tl_x, sq2_tl_y),                         # 7: Top left of square 2
    (sq2_bl_x, sq2_bl_y),                         # 8: Bottom left of square 2
    (sq1_tl_x, sq1_tl_y),                         # 9: Top left of square 1
    (rect_center_x, rect_y1),                     # 11: Center top of rectangle
    (rect_x0, rect_y1),                           # 12: Top left of rectangle
    (rect_x0, rect_y0)                            # 13: Back to bottom left to close
]

result = (
    cq.Workplane("XY")
      .polyline(profile_pts)
      .close()
      .extrude(extrude_depth)
)

# Export as STL
result.val().exportStl("CoT.stl")
