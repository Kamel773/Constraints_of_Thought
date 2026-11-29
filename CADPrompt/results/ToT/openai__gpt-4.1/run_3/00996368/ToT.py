import cadquery as cq

# Rectangle dimensions
rect_width = 0.399631
rect_height = 0.091591

# Semi-hexagon parameters
semi_hex_length = (2/3) * rect_width
semi_hex_max_width = 0.188808  # height of hexagon
extrude_depth = 0.133054

# Create a new workplane
wp = cq.Workplane("XY")

# Start at (0,0). Draw the rectangle
rect = wp.moveTo(0, 0).rect(rect_width, rect_height, forConstruction=False)

# Draw the semi-hexagon attached to the left long edge
# The semi-hexagon base is aligned with the left edge of the rectangle
def semi_hex_points(length, width):
    # The base runs along y from 0 to rect_height, at x=0
    # Semi-hexagon extends to the left (negative x direction)
    # Height from base to farthest point = width/2
    # We'll make three points: bottom, far-left, top
    x0, y0 = 0, 0
    x1, y1 = -length, 0
    x2, y2 = -length, rect_height
    x3, y3 = 0, rect_height
    # Hexagon width is centered vertically on rectangle
    # Calculate vertical offset for centering
    y_offset = (rect_height - semi_hex_max_width) / 2
    # Hexagon vertices for a regular hexagon, halved (3 points)
    # Start at (0, y_mid - w/2), go to (-l, y_mid - w/2),
    # then to (-l, y_mid + w/2), then to (0, y_mid + w/2),
    # and back to (0, y_mid - w/2)
    y_bot = y_offset
    y_top = y_offset + semi_hex_max_width
    v0 = (0, y_bot)
    v1 = (-length/2, y_bot)
    v2 = (-length, (y_bot + y_top)/2)
    v3 = (-length/2, y_top)
    v4 = (0, y_top)
    return [v0, v1, v2, v3, v4]

# Get the hexagon points
hex_pts = semi_hex_points(semi_hex_length, semi_hex_max_width)

# Make the profile
profile = (
    cq.Workplane("XY")
    # Draw rectangle
    .polyline([
        (0, 0),
        (rect_width, 0),
        (rect_width, rect_height),
        (0, rect_height),
        (0, 0)
    ])
    # Draw semi-hexagon on left edge
    .moveTo(*hex_pts[0])
    .polyline(hex_pts[1:])
    .close()
)

# Extrude the sketch
result = profile.extrude(extrude_depth)

# Export to STL
result.val().exportStl("ToT.stl")