import cadquery as cq

# Dimensions
rect_length = 0.75           # Rectangle length (X)
rect_height = 0.0018         # Rectangle height (Y)
rect_width = 0.042           # Given as reference for proportions
extrude_depth = 0.84         # 20 * rect_width

sq1_size = 0.021             # First square side (about half the rectangle width)
sq2_size = 0.0192            # Second square side (slightly smaller)

# Rectangle origin: bottom-left at (0, 0)
rect_x0, rect_y0 = 0, 0

# Rectangle points
rect_bl = (rect_x0, rect_y0)
rect_br = (rect_x0 + rect_length, rect_y0)
rect_tr = (rect_x0 + rect_length, rect_y0 + rect_height)
rect_tl = (rect_x0, rect_y0 + rect_height)

# First square placement:
# Its bottom right aligns with rectangle top right,
# and its bottom left aligns with the vertical line through the rectangle's center.
# Rectangle center X:
rect_cx = rect_x0 + rect_length / 2
sq1_bottom_y = rect_y0 + rect_height
sq1_bl = (rect_cx, sq1_bottom_y)  # bottom left
sq1_br = rect_tr                  # bottom right
sq1_tl = (rect_cx, sq1_bottom_y + sq1_size)
sq1_tr = (rect_tr[0], sq1_bottom_y + sq1_size)

# Second square placement:
# Its bottom right aligns with the top right of square 1
sq2_br = sq1_tr                   # bottom right
sq2_bl = (sq2_br[0] - sq2_size, sq2_br[1])
sq2_tl = (sq2_bl[0], sq2_bl[1] + sq2_size)
sq2_tr = (sq2_br[0], sq2_br[1] + sq2_size)

# Build the profile as a single closed wire
profile_pts = [
    rect_bl,    # Rectangle bottom left
    rect_br,    # Rectangle bottom right
    rect_tr,    # Rectangle top right
    sq1_br,     # Square 1 bottom right (same as rect_tr)
    sq1_tr,     # Square 1 top right
    sq2_br,     # Square 2 bottom right
    sq2_tr,     # Square 2 top right
    sq2_tl,     # Square 2 top left
    sq2_bl,     # Square 2 bottom left
    sq1_tl,     # Square 1 top left
    sq1_bl,     # Square 1 bottom left
    rect_tl,    # Rectangle top left
    rect_bl     # Close the profile
]

# Ensure that all points are 2D tuples and not repeated consecutively
# Remove any consecutive duplicate points
from itertools import groupby
profile_pts = [k for k, _ in groupby(profile_pts)]

# Create the 2D profile
profile = (
    cq.Workplane("XY")
      .polyline(profile_pts)
      .close()
)

# Extrude the profile
solid = profile.extrude(extrude_depth)

# Export as STL using the correct CadQuery API
solid.val().exportStl("MCTS.stl")