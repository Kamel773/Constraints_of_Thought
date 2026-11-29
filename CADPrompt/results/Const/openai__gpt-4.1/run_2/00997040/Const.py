import cadquery as cq

# Define key dimensions
rectangle_length = 0.75
rectangle_height = 0.0018
rectangle_width = 0.042

square1_side = 0.021  # Half the rectangle width
square2_side = 0.0192

extrude_depth = 20 * rectangle_width  # 0.84

# Calculate key coordinates
# Rectangle base: lower left at (0, 0), lower right at (rectangle_length, 0)
rect_ll = (0, 0)
rect_lr = (rectangle_length, 0)
rect_ul = (0, rectangle_height)
rect_ur = (rectangle_length, rectangle_height)

rect_center_x = rectangle_length / 2

# Square 1: Bottom right at rectangle's top right, bottom left at vertical center over rectangle's top edge
sq1_br = rect_ur  # (rectangle_length, rectangle_height)
sq1_bl = (rect_center_x, rectangle_height)
sq1_tr = (rectangle_length, rectangle_height + square1_side)
sq1_tl = (rect_center_x, rectangle_height + square1_side)

# Square 2: Bottom right at square1 top right
sq2_br = sq1_tr  # (rectangle_length, rectangle_height + square1_side)
sq2_tl_x = sq2_br[0] - square2_side
sq2_tl_y = sq2_br[1] + square2_side
sq2_bl_x = sq2_br[0] - square2_side
sq2_bl_y = sq2_br[1]
sq2_tr_x = sq2_br[0]
sq2_tr_y = sq2_br[1] + square2_side

sq2_bl = (sq2_bl_x, sq2_bl_y)
sq2_br = (sq2_br[0], sq2_br[1])
sq2_tr = (sq2_tr_x, sq2_tr_y)
sq2_tl = (sq2_tl_x, sq2_tl_y)

# Collect points in proper order for a closed profile
points = [
    rect_ll,            # Rectangle lower left
    rect_lr,            # Rectangle lower right
    rect_ur,            # Rectangle upper right (top right)
    sq1_br,             # Square1 bottom right (same as rect_ur)
    sq1_tr,             # Square1 top right
    sq2_tr,             # Square2 top right
    sq2_tl,             # Square2 top left
    sq2_bl,             # Square2 bottom left
    sq2_br,             # Square2 bottom right (same as sq1_tr)
    sq1_tr,             # Square1 top right (already visited above)
    sq1_tl,             # Square1 top left
    sq1_bl,             # Square1 bottom left
    rect_ul,            # Rectangle upper left
    rect_ll             # Close the loop
]

# Remove duplicate points in sequence for wire creation
from collections import OrderedDict
def remove_consecutive_duplicates(pts):
    result = []
    prev = None
    for pt in pts:
        if pt != prev:
            result.append(pt)
        prev = pt
    return result

points_clean = remove_consecutive_duplicates(points)

# Build the profile as a polyline
profile = (
    cq.Workplane("XY")
    .polyline(points_clean)
    .close()
)

# Extrude the profile
solid = profile.extrude(extrude_depth)

# Export to STL
solid.val().exportStl("Const.stl")