import cadquery as cq

# Dimensions
rect_width = 0.75
rect_length = 0.75
semi_diam = 0.75
semi_rad = semi_diam / 2
extrude_height = 0.16071
hole_diam = semi_diam / 4
hole_rad = hole_diam / 2

# The rectangle sits above the semi-circle; base is at y=0
# Sketch origin at (0,0), bottom center of tag
# Rectangle top edge is at y=rect_length, bottom at y=semi_rad
# Semi-circle center at (0, semi_rad)

# Create the U-shaped profile
profile = (
    cq.Workplane("XY")
    .moveTo(-rect_width/2, semi_rad)          # Start at lower left corner of rectangle
    .lineTo(-rect_width/2, rect_length + semi_rad)   # Up left edge
    .lineTo(rect_width/2, rect_length + semi_rad)    # Across top
    .lineTo(rect_width/2, semi_rad)          # Down right edge
    .threePointArc((semi_rad, 0), (0, 0))    # Lower right quarter circle to bottom center
    .threePointArc((-semi_rad, 0), (-rect_width/2, semi_rad)) # Lower left quarter circle to start
    .close()
)

# Extrude the U profile
solid = profile.extrude(extrude_height)

# Cut the circular hole at the center of the semi-circle
result = solid.faces("<Z").workplane(centerOption="CenterOfBoundBox").center(0, semi_rad).hole(hole_diam)

result.val().exportStl("MCTS_with_Const.stl")
