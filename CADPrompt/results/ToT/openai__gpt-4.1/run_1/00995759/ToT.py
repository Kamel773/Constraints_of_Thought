import cadquery as cq

# Dimensions
length = 0.75       # X direction
width = 0.5        # Y direction
height = 0.375     # Z direction
semi_dia = 0.5357  # Diameter of the semi-circular cutout
semi_rad = semi_dia / 2

# Create base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Semi-circular cutout on one of the longer sides (length side)
# Place the center of the semi-circle on the side, centered along Y
# The rectangle is centered at (0,0), so the longer side is at x = +/- length/2
semi_circle_center_x = length / 2
semi_circle_center_y = 0

# Sketch the semi-circle on the positive X face
cut = (
    cq.Workplane("XY")
    .workplane(offset=height/2)
    .moveTo(semi_circle_center_x, semi_circle_center_y)
    .transformed(rotate=(90,0,0))  # Make sketch face the X direction
    .center(0, 0)
    .radiusArc((0, semi_rad), -semi_rad)
    .radiusArc((0, -semi_rad), -semi_rad)
    .close()
    .extrude(-height)  # Negative extrusion inward
)

# Cut the semi-circle from the base
final = result.cut(cut)

# Export as STL
final.val().exportStl("ToT.stl")