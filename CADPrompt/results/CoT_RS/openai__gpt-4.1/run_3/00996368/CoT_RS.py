import cadquery as cq

# Rectangle dimensions
rect_width = 0.399631
rect_height = 0.091591
extrude_height = 0.133054

# Semi-hexagon parameters
semi_hex_length = (2/3) * rect_width  # Length along rectangle's long edge
semi_hex_max_width = 0.188808         # Max width (vertical span of hexagon)

# Start a new workplane
wp = cq.Workplane("XY")

# Draw the rectangle (bottom left corner at (0,0))
rect = wp.moveTo(0, 0).rect(rect_width, rect_height, forConstruction=False)

# Coordinates for the semi-hexagon (attached to the bottom edge of the rectangle)
rect_start = (0, 0)
rect_end = (rect_width, 0)

# Semi-hexagon starts at (0,0) and extends to (semi_hex_length, 0)
hex_start_x = 0
hex_end_x = semi_hex_length
hex_center_y = -semi_hex_max_width / 2  # Below the rectangle

# To make a semi-hexagon, we use 4 points (3 segments): left, upper vertex, right, lower vertex
# We'll use half a regular hexagon (flat face up), attached to the bottom edge
# Calculate the points
from math import tan, radians
hex_half_width = semi_hex_max_width / 2
hex_dx = semi_hex_length / 2

def semi_hex_points():
    # Left corner (start)
    p0 = (hex_start_x, 0)
    # Upper left hex vertex
    p1 = (hex_start_x + hex_dx - hex_half_width / tan(radians(30)), -hex_half_width)
    # Upper right hex vertex
    p2 = (hex_start_x + hex_dx + hex_half_width / tan(radians(30)), -hex_half_width)
    # Right corner (end)
    p3 = (hex_end_x, 0)
    return [p0, p1, p2, p3]

hex_pts = semi_hex_points()

# Build the combined profile
profile = (
    wp.moveTo(0, 0)  # Start at lower-left of rectangle
      .lineTo(rect_width, 0)
      .lineTo(rect_width, rect_height)
      .lineTo(0, rect_height)
      .close()
      # Now build the semi-hexagon on the bottom edge, starting at (0,0)
      .moveTo(*hex_pts[0])
      .lineTo(*hex_pts[1])
      .lineTo(*hex_pts[2])
      .lineTo(*hex_pts[3])
      .close()
)

# Combine the two regions using a union
result = profile.combine()  # Ensure the profile is a single region

# Extrude to make 3D
solid = result.extrude(extrude_height)

# Export as STL
solid.val().exportStl("CoT_RS.stl")