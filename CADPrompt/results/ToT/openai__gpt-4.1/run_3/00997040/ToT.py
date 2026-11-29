import cadquery as cq

# Key dimensions
rect_length = 0.75
rect_height = 0.0018
rect_width = 0.042

square1_size = 0.021  # First square (about half the width)
square2_size = 0.0192  # Second, slightly smaller square
extrude_depth = 0.84  # 20x the width

# Rectangle base (starts at origin)
rect_x0 = 0
rect_y0 = 0
rect_x1 = rect_length
rect_y1 = rect_height

# First square positioning
# Bottom right corner of square1 aligns with top right of rectangle
# Bottom left corner of square1 aligns with vertical centerline of rectangle
square1_br_x = rect_x1
square1_br_y = rect_y1
square1_bl_x = rect_length / 2
square1_bl_y = rect_y1

# So square1 is from (rect_length/2, rect_height) to (rect_length, rect_height+square1_size)
square1_tr_x = rect_x1
square1_tr_y = rect_y1 + square1_size
square1_tl_x = rect_length / 2
square1_tl_y = rect_y1 + square1_size

# Second square positioning
# Bottom right corner aligns with top right of first square
square2_br_x = square1_tr_x
square2_br_y = square1_tr_y
square2_tl_x = square2_br_x - square2_size
square2_tl_y = square2_br_y + square2_size

# Build the profile by defining a wire through all points in order (clockwise)
profile_pts = [
    (rect_x0, rect_y0),  # rectangle bottom left
    (rect_x1, rect_y0),  # rectangle bottom right
    (rect_x1, rect_y1),  # rectangle top right
    (square1_bl_x, square1_bl_y), # square1 bottom left
    (square1_tl_x, square1_tl_y), # square1 top left
    (square1_tr_x, square1_tr_y), # square1 top right
    (square2_tl_x, square2_tl_y), # square2 top left
    (square2_br_x, square2_br_y), # square2 bottom right
    (rect_x0, rect_y1),  # rectangle top left
    (rect_x0, rect_y0)   # close the loop
]

# Create 2D profile
profile = cq.Workplane("XY").polyline(profile_pts).close()

# Extrude to 3D
result = profile.extrude(extrude_depth)

# Export as STL
result.val().exportStl("ToT.stl")