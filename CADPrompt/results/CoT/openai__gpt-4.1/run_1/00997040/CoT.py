import cadquery as cq

# Dimensions
total_length = 0.75
rect_width = 0.042
rect_height = 0.0018  # Thin rectangle
sq1_side = 0.021  # First square (half the width)
sq2_side = 0.0192  # Slightly smaller square
extrude_depth = rect_width * 20  # 0.84

# Rectangle corners
rect_left = 0
rect_right = total_length
rect_bottom = 0
rect_top = rect_height

# Center X
center_x = rect_left + total_length / 2 - sq1_side / 2  # Correct: center the square horizontally

# --- Square 1 ---
# Its bottom left should be aligned to center_x (horizontally)
sq1_bl_x = center_x
sq1_bl_y = rect_top
sq1_br_x = sq1_bl_x + sq1_side
sq1_br_y = rect_top
sq1_tl_x = sq1_bl_x
sq1_tl_y = rect_top + sq1_side
sq1_tr_x = sq1_br_x
sq1_tr_y = sq1_tl_y

# --- Square 2 ---
# Its bottom left is at sq1_tr_x - sq2_side, sq1_tr_y
sq2_bl_x = sq1_tr_x - sq2_side
sq2_bl_y = sq1_tr_y
sq2_br_x = sq1_tr_x
sq2_br_y = sq1_tr_y
sq2_tl_x = sq2_bl_x
sq2_tl_y = sq2_bl_y + sq2_side
sq2_tr_x = sq2_br_x
sq2_tr_y = sq2_br_y + sq2_side

# Build the closed profile as a polyline, starting at lower left, clockwise
profile_pts = [
    (rect_left, rect_bottom),                 # Lower left rectangle
    (rect_right, rect_bottom),                # Lower right rectangle
    (rect_right, rect_top),                   # Upper right rectangle
    (sq1_br_x, sq1_br_y),                     # Bottom right square 1
    (sq1_tr_x, sq1_tr_y),                     # Top right square 1
    (sq2_br_x, sq2_br_y),                     # Bottom right square 2
    (sq2_tr_x, sq2_tr_y),                     # Top right square 2
    (sq2_tl_x, sq2_tl_y),                     # Top left square 2
    (sq2_bl_x, sq2_bl_y),                     # Bottom left square 2
    (sq1_tl_x, sq1_tl_y),                     # Top left square 1
    (sq1_bl_x, sq1_bl_y),                     # Bottom left square 1
    (rect_left, rect_top),                    # Upper left rectangle
    (rect_left, rect_bottom)                  # Close
]

# Ensure all points are 2D tuples and all coordinates are float (not arrays or vectors).
profile_pts = [(float(x), float(y)) for (x, y) in profile_pts]

# Remove duplicate consecutive points (the close will be handled by .close())
profile_pts = [profile_pts[0]] + [pt for i, pt in enumerate(profile_pts[1:]) if pt != profile_pts[i]]

# Create the CadQuery object
result = (
    cq.Workplane("XY")
    .polyline(profile_pts)
    .close()
    .extrude(extrude_depth)
)

# Export as STL
result.val().exportStl("CoT.stl")
