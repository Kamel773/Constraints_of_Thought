import cadquery as cq
import math

# Dimensions
rect_w = 0.399631
rect_h = 0.091591
extrude_h = 0.133054
semihex_len = rect_w * 2 / 3  # 0.2664206666666667
semihex_w = 0.188808

# Rectangle: bottom left at (0,0), width along X, height along Y
# Semi-hexagon: attached to bottom edge, starts at (0,0), extends to (semihex_len,0)
# Semi-hexagon: three sides (half hex), apex at (semihex_len/2, -semihex_w)

# Build the profile as a closed wire
profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)                       # Start at bottom left of rectangle
    .lineTo(semihex_len/2, -semihex_w)  # Apex of semi-hexagon (protrudes below rectangle)
    .lineTo(semihex_len, 0)             # End of semi-hexagon, base right point
    .lineTo(rect_w, 0)                  # Bottom right of rectangle
    .lineTo(rect_w, rect_h)             # Top right
    .lineTo(0, rect_h)                  # Top left
    .close()
)

result = profile.extrude(extrude_h, both=False)
result.val().exportStl("MCTS_with_Const.stl")
