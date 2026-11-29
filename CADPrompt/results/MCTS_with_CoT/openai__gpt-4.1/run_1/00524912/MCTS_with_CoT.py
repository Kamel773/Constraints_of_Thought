import cadquery as cq
# Parameters
LARGE_LEN = 0.416808
LARGE_WID = 0.033235
LARGE_HT = 0.75
SMALL_LEN = 0.211685
SMALL_WID = 0.065736
SMALL_HT = 0.411987
PADDING = 0.0065309
# Create the large rectangle (door) in X-Y plane
large_rect = cq.Workplane('XY').rect(LARGE_LEN, LARGE_WID).extrude(LARGE_HT)
# The center of the large rectangle is at (0,0,0)
# Create the small rectangle (hinge) in Y-Z plane, rotated 90 degrees around Z
# Start in XY, then rotate and translate
small_rect = (
    cq.Workplane('XY')
    .rect(SMALL_LEN, SMALL_WID)
    .extrude(SMALL_HT)
    .rotate((0,0,0), (0,0,1), 90) # rotate 90 deg around Z to make in YZ
)
# Positioning the small rectangle:
# After rotation, its local axes are X'->Y, Y'->-X, Z'->Z.
# To connect at one edge to the larger rectangle, align one long edge (SMALL_LEN) flush with a long edge of the large rectangle (LARGE_LEN), and pad from the base by PADDING.
# Large rectangle spans X: [-LARGE_LEN/2, LARGE_LEN/2], Y: [-LARGE_WID/2, LARGE_WID/2], Z: [0, LARGE_HT]
# Small rectangle after rotation spans Y: [-SMALL_LEN/2, SMALL_LEN/2] (from X), X: [-SMALL_WID/2, SMALL_WID/2] (from Y), Z: [0, SMALL_HT]
# To attach along the negative X edge of the large rectangle:
# Place the center of the small rectangle at X = -LARGE_LEN/2 - SMALL_WID/2
# Center Y = 0
# Place the bottom of small rectangle at Z = PADDING, so center Z = PADDING + SMALL_HT/2
small_x = -LARGE_LEN/2 - SMALL_WID/2
small_y = 0
small_z = PADDING + SMALL_HT/2
small_rect = small_rect.translate((small_x, small_y, small_z))
# Combine the solids
result = large_rect.union(small_rect)
result.val().exportStl("MCTS_with_CoT.stl")