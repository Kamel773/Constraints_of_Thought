import cadquery as cq
# Dimensions
rect_length = 0.75
rect_width = 0.75
semi_dia = 0.75
semi_rad = semi_dia/2
thickness = 0.16071
cutout_dia = semi_dia / 4
cutout_rad = cutout_dia / 2
# The rectangle's bottom edge will be merged with the semi-circle
# Start sketching from (0,0)
# Draw rectangle from (-(rect_width/2), 0) upward
profile = (
    cq.Workplane("XY")
    .moveTo(-rect_width/2, 0)
    .lineTo(rect_width/2, 0)
    .lineTo(rect_width/2, rect_length)
    .lineTo(-rect_width/2, rect_length)
    .close()
    # Add semi-circle at bottom
    .moveTo(0, 0)
    .radiusArc((semi_rad, 0), -semi_rad) # right half
    .radiusArc((0, 0), -semi_rad)       # left half (closing)
)
solid = profile.extrude(thickness)
# Cutout at center of semi-circle at bottom
cutout_center = (0, 0, thickness/2)
result = solid.faces("<Z").workplane(centerOption="CenterOfMass").center(0, 0).hole(cutout_dia, depth=thickness)
result.val().exportStl("MCTS_with_Const.stl")