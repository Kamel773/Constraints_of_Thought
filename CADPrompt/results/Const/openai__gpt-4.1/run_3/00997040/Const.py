import cadquery as cq
from cadquery import Vector

# Parameters
length = 0.75         # Rectangle length (X direction)
rect_height = 0.0018  # Rectangle height (Y direction)
rect_width = 0.042    # Rectangle width (for reference, not used in sketch)
sq1_side = 0.021      # First square side (half the rectangle width)
sq2_side = 0.0192     # Second square side (slightly smaller)
depth = 0.84          # Extrusion depth (20x rectangle width)

# Helper function: Convert all tuples to cadquery Vectors
def to_vecs(ptlist):
    return [Vector(*pt) for pt in ptlist]

# Key Points (2D profile)
# Rectangle lower left at (0, 0)
rect_ll = (0, 0)
rect_lr = (length, 0)
rect_ul = (0, rect_height)
rect_ur = (length, rect_height)
rect_center_x = length / 2

# First square
# Bottom right corner aligns with rectangle top right
sq1_br = rect_ur
# Bottom left aligns with vertical line through rectangle center at rectangle.top.y
sq1_bl = (rect_center_x, rect_height)
# The square's bottom edge runs from sq1_bl to sq1_br (width = sq1_side)
# Top right corner is offset above bottom right by sq1_side in y
sq1_tr = (sq1_br[0], sq1_br[1] + sq1_side)
sq1_tl = (sq1_bl[0], sq1_bl[1] + sq1_side)

# Second square (on top of first)
# Bottom right aligns with first square's top right
sq2_br = sq1_tr
# Bottom left is offset left by sq2_side
sq2_bl = (sq2_br[0] - sq2_side, sq2_br[1])
# Top right is sq2_br shifted up by sq2_side
sq2_tr = (sq2_br[0], sq2_br[1] + sq2_side)
sq2_tl = (sq2_bl[0], sq2_bl[1] + sq2_side)

# Build the closed profile as per step 8
profile_pts = [
    rect_ll,      # rectangle.lower_left
    rect_lr,      # rectangle.lower_right
    rect_ur,      # rectangle.top_right
    sq1_tr,       # square1.top_right  (fixed: skip duplicate points)
    sq2_tr,       # square2.top_right
    sq2_tl,       # square2.top_left
    sq2_bl,       # square2.bottom_left
    sq1_tl,       # square1.top_left
    sq1_bl,       # square1.bottom_left
    rect_ul,      # rectangle.top_left
    rect_ll       # rectangle.lower_left (close loop)
]

# Convert tuple points to Vectors
profile_vecs = to_vecs(profile_pts)

# Create 2D profile and extrude
result = (
    cq.Workplane("XY")
      .polyline(profile_vecs)
      .close()
      .extrude(depth)
)

# Export the result as STL
result.val().exportStl("Const.stl")