import cadquery as cq

# Parameters
rect_length = 0.75
rect_height = 0.0018
rect_width = 0.042  # Provided for reference (not used directly in profile)
square1_side = 0.021  # Half the width
square2_side = 0.0192
extrude_depth = 0.84  # 20 * rect_width

# Helper points
# Origin (0,0) is bottom left of rectangle
rect_bl = (0.0, 0.0)  # bottom left
rect_br = (rect_length, 0.0)  # bottom right
rect_tl = (0.0, rect_height)  # top left
rect_tr = (rect_length, rect_height)  # top right

rect_center_x = rect_length / 2.0

# First square:
# Bottom edge runs from (rect_center_x, rect_height) to (rect_length, rect_height)
square1_bl = (rect_center_x, rect_height)
square1_br = (rect_length, rect_height)
square1_tr = (rect_length, rect_height + square1_side)
square1_tl = (rect_center_x, rect_height + square1_side)

# Second square:
square2_br = square1_tr
square2_bl = (square1_tr[0] - square2_side, square1_tr[1])
square2_tl = (square2_bl[0], square2_bl[1] + square2_side)
square2_tr = (square2_br[0], square2_br[1] + square2_side)

# To avoid duplicate consecutive points (which can cause BRep errors), ensure there are no immediate repeats
profile_pts = [
    rect_bl,       # 1
    rect_br,       # 2
    rect_tr,       # 3
    square1_tr,    # 4
    square2_tr,    # 5
    square2_tl,    # 6
    square2_bl,    # 7
    square1_tl,    # 8
    square1_bl,    # 9
    rect_tl,       # 10
    rect_bl        # 11 (close)
]

# Make the 2D sketch
result = (
    cq.Workplane("XY")
      .polyline(profile_pts)
      .close()
      .extrude(extrude_depth)
)

# Export as STL
result.val().exportStl("Const.stl")