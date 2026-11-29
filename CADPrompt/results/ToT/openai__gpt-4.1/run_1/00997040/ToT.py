import cadquery as cq

# Dimensions
rect_length = 0.75
rect_height = 0.0018  # ~1/20th of the width
rect_width = 0.042

sq1_side = 0.021  # First square's side length (about half the width)
sq2_side = 0.0192  # Second square's side length (slightly smaller)

extrude_depth = 0.84  # About 20x the width

# Rectangle lower left corner at (0,0), rectangle along x-axis
# Rectangle coordinates
rect_bl = (0, 0)
rect_tl = (0, rect_height)
rect_tr = (rect_length, rect_height)
rect_br = (rect_length, 0)

# First square (sq1):
# Its bottom right corner aligns with rectangle's top right (rect_tr)
# Its bottom left corner aligns with vertical center of rectangle (x = rect_length/2, y = rect_height)
# So, bottom right = rect_tr = (rect_length, rect_height)
# bottom left = (rect_length/2, rect_height)
# Since the square is aligned horizontally, the top left is (rect_length/2, rect_height + sq1_side)
# top right = (rect_length, rect_height + sq1_side)

sq1_br = rect_tr
sq1_bl = (rect_length/2, rect_height)
sq1_tl = (rect_length/2, rect_height + sq1_side)
sq1_tr = (rect_length, rect_height + sq1_side)

# Second square (sq2):
# Its bottom right corner aligns with sq1's top right (sq1_tr)
# So, bottom right = sq1_tr
# bottom left = (sq1_tr[0] - sq2_side, sq1_tr[1])
# top left = (sq1_tr[0] - sq2_side, sq1_tr[1] + sq2_side)
# top right = (sq1_tr[0], sq1_tr[1] + sq2_side)

sq2_br = sq1_tr
sq2_bl = (sq1_tr[0] - sq2_side, sq1_tr[1])
sq2_tl = (sq2_bl[0], sq2_bl[1] + sq2_side)
sq2_tr = (sq2_br[0], sq2_br[1] + sq2_side)

# Define the profile points in order (clockwise or counterclockwise, forming a closed shape)
profile_pts = [
    rect_bl,       # Rectangle bottom left
    rect_tl,       # Rectangle top left
    sq1_bl,        # First square bottom left
    sq1_tl,        # First square top left
    sq1_tr,        # First square top right (== sq2_br)
    sq2_tr,        # Second square top right
    sq2_tl,        # Second square top left
    sq2_bl,        # Second square bottom left
    sq2_br,        # Second square bottom right (== sq1_tr)
    sq1_br,        # First square bottom right (== rect_tr)
    rect_br        # Rectangle bottom right
]

# Build the part
result = (
    cq.Workplane("XY")
    .polyline(profile_pts)
    .close()
    .extrude(extrude_depth)
)

# Export as STL
result.val().exportStl("ToT.stl")