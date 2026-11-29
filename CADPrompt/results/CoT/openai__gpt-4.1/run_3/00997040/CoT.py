import cadquery as cq

# Dimensions
total_length = 0.75          # Length of the rectangle (X direction)
rect_height = 0.0018         # Height of rectangle (Y direction)
rect_width = 0.042           # The 'width' (used for other features)
square1_side = 0.021         # First square's side (half the width)
square2_side = 0.0192        # Second square's side (slightly smaller)
extrude_depth = 0.84         # 20x the width

# Calculate key coordinates
rect_x0 = 0                  # Left edge X
rect_x1 = total_length       # Right edge X
rect_y0 = 0                  # Bottom Y
rect_y1 = rect_height        # Top Y
rect_xc = (rect_x0 + rect_x1) / 2   # Center X

# First square placement
# Bottom right of square aligns with (rect_x1, rect_y1)
# Bottom left aligns with vertical through center
sq1_br = (rect_x1, rect_y1)
sq1_bl = (rect_xc, rect_y1)
sq1_tl = (rect_xc, rect_y1 + square1_side)
sq1_tr = (rect_x1, rect_y1 + square1_side)

# Second (smaller) square placement
# Bottom right of this square aligns with (rect_x1, rect_y1 + square1_side)
sq2_br = (rect_x1, rect_y1 + square1_side)
sq2_bl = (rect_x1 - square2_side, rect_y1 + square1_side)
sq2_tl = (rect_x1 - square2_side, rect_y1 + square1_side + square2_side)
sq2_tr = (rect_x1, rect_y1 + square1_side + square2_side)

# Construct the polyline profile
points = [
    (rect_x0, rect_y0),                # Bottom left of rectangle
    (rect_x1, rect_y0),                # Bottom right of rectangle
    (rect_x1, rect_y1),                # Top right of rectangle (start of square1)
    (rect_xc, rect_y1),                # Bottom left of square1
    (rect_xc, rect_y1 + square1_side), # Top left of square1
    (rect_x1, rect_y1 + square1_side), # Top right of square1 (bottom right of square2)
    (rect_x1 - square2_side, rect_y1 + square1_side), # Bottom left of square2
    (rect_x1 - square2_side, rect_y1 + square1_side + square2_side), # Top left of square2
    (rect_x1, rect_y1 + square1_side + square2_side),                # Top right of square2
    (rect_x1, rect_y0),                # Down right edge
    (rect_x0, rect_y0)                 # Close profile
]

profile = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(extrude_depth)
)

profile.val().exportStl("CoT.stl")