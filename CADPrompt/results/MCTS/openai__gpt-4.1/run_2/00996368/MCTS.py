import cadquery as cq
import math

# Dimensions
rect_width = 0.399631
rect_height = 0.091591
extrude_height = 0.133054
hex_width = 0.188808
hex_length = (2/3)*rect_width

# Rectangle lower left at (0,0)
# Rectangle points: (0,0), (rect_width,0), (rect_width,rect_height), (0,rect_height)

# Semi-hexagonal section parameters
# Attach to bottom edge, start at (0,0), extends hex_length along X
# The semi-hexagon will be a hexagon cut in half along its axis, flat edge aligned to rectangle edge.

# Calculate the center and vertices of the semi-hexagon
# The full width across flats of a hexagon (flat to flat) is hex_width
# The distance from flat to center is r = hex_width/2
r = hex_width / 2
# The length of the segment along the X axis is hex_length

# The center of the semi-hexagon is at (hex_length/2, 0), below the rectangle, at y = 0
center_x = hex_length / 2
center_y = 0

# The hexagon points (for a regular hexagon centered at (center_x, center_y))
# We'll use only the lower half (angles: -150, -90, -30, 30, 90, 150), but attach the flat edge to the rectangle edge (y=0)
# For the semi-hexagon, we want the three points along the bottom: angles -150, -90, -30 (in radians)
angles = [math.radians(a) for a in [-150, -90, -30, 30, 90, 150]]
hex_points = [(center_x + r*math.cos(a), center_y + r*math.sin(a)) for a in angles]
# The semi-hexagon is the portion below y=0 (angles: -150, -90, -30)
semi_hex_points = [hex_points[0], hex_points[1], hex_points[2]]

# Now, build the combined profile:
# Start at (0,0) - lower left of rectangle
# Move to (rect_width,0) - lower right
# Up to (rect_width,rect_height)
# Left to (0,rect_height)
# Down to (0,0)
# At (0,0), begin the semi-hex section from (0,0) to (hex_length,0)
# From (0,0), go to the first semi-hex point (leftmost), then to the next two points, and back to (hex_length,0)

# Rectangle outline
rect_pts = [
    (0, 0),
    (rect_width, 0),
    (rect_width, rect_height),
    (0, rect_height)
]

# Points for the semi-hex section (attached below the rectangle)
# The two end points are (0,0) and (hex_length,0). The three outer points are the semi-hex points, ordered from left to right.
# Let's sort the semi-hex points by x value to ensure correct order
semi_hex_points_sorted = sorted(semi_hex_points, key=lambda p: p[0])

# Build the wire (closed profile)
profile = (
    cq.Workplane("XY")
    .polyline(rect_pts)
    .close()
    # Move to (0,0), draw the semi-hex section
    .moveTo(0, 0)
    .lineTo(semi_hex_points_sorted[0][0], semi_hex_points_sorted[0][1])
    .lineTo(semi_hex_points_sorted[1][0], semi_hex_points_sorted[1][1])
    .lineTo(semi_hex_points_sorted[2][0], semi_hex_points_sorted[2][1])
    .lineTo(hex_length, 0)
    .close()
)

result = profile.extrude(extrude_height)

result.val().exportStl("MCTS.stl")