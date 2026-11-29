import cadquery as cq

# Dimensions
rect_width = 0.75        # width (X direction)
rect_length = 0.75       # length (Y direction)
semi_diam = 0.75         # diameter of semi-circle
semi_rad = semi_diam / 2
extrude_height = 0.16071
cutout_diam = semi_diam / 4  # 0.1875
cutout_rad = cutout_diam / 2

# Build the U-shaped tag profile
# The rectangle sits on top of the semi-circle
# The semi-circle's center is at (0, 0); rectangle runs from (-rect_width/2, 0) up to (rect_width/2, rect_length)
profile = (
    cq.Workplane("XY")
    # Draw rectangle (from -rect_width/2, 0) up to (rect_width/2, rect_length)
    .moveTo(-rect_width/2, 0)
    .lineTo(-rect_width/2, rect_length)
    .lineTo(rect_width/2, rect_length)
    .lineTo(rect_width/2, 0)
    # Draw semi-circle from (rect_width/2, 0) to (-rect_width/2, 0), centered at (0, 0)
    .threePointArc((0, -semi_rad), (-rect_width/2, 0))
    .close()
)

result = profile.extrude(extrude_height)

# Cut the hole at the center of the semi-circle (center at (0, 0))
result = result.faces('>Z').workplane(origin=(0, 0, 0)).hole(cutout_diam, depth=extrude_height)

result.val().exportStl("MCTS_with_Const.stl")
