import cadquery as cq
# Dimensions
rect_length = 0.75
rect_width = 0.75
semi_dia = 0.75
semi_rad = semi_dia / 2
thickness = 0.16071
cutout_dia = semi_dia / 4
cutout_rad = cutout_dia / 2
# Rectangle is above, semi-circle is tangent at y=0
# Rectangle: width along X, height along Y, bottom edge at y=0
# Semi-circle: center at (0,0), bottom of rectangle at y=0
# Build the 2D profile
profile = (
    cq.Workplane("XY")
    # Start at left of rectangle bottom
    .moveTo(-rect_width/2, 0)
    .lineTo(rect_width/2, 0)  # bottom edge
    .lineTo(rect_width/2, rect_length)  # right edge up
    .lineTo(-rect_width/2, rect_length)  # top edge left
    .close()  # left edge down
    # Add semi-circle at bottom
    .moveTo(semi_rad, 0)
    .threePointArc((0, -semi_rad), (-semi_rad, 0))
    .close()
)
solid = profile.extrude(thickness)
# Cutout: center at (0, -semi_rad), through the full thickness
result = solid.faces("<Z").workplane().center(0, -semi_rad).hole(cutout_dia)
result.val().exportStl("MCTS_with_Const.stl")
