import cadquery as cq
import math

# Dimensions
total_length = 0.399631
rect_height = 0.091591
semihex_length = (2/3) * total_length  # 2/3rds of the rectangle's length
semihex_width = 0.188808
extrude_thickness = 0.133054

# Rectangle points (start at (0,0))
rect_pts = [
    (0, 0),
    (total_length, 0),
    (total_length, rect_height),
    (0, rect_height)
]

# Semi-hexagon attached to bottom edge (y=0), starting at (0,0)
# A regular hexagon has interior angles 120deg, so each edge is separated by 60deg
# We'll use 4 points (3 segments) to make a 'half-hexagon' (flat on the rectangle side)
# The semi-hexagon starts at (0,0) and ends at (semihex_length,0), with maximum width (height from base to farthest vertex) = semihex_width

# Calculate the 3 vertices of a regular hexagon (centered at (0,0), flat-to-flat width = semihex_width)
# But for our case, we want the 'flat' at y=0, and extend upwards the hex arc

# The three points (besides the flat base) will be at 60, 120, and 180 degrees from the start
# But we want only the top arc
n_segments = 3

def hex_arc_pts(start, end, width, n_segments=3):
    # start, end: (x,y), on y=0
    # width: maximum offset in +y
    # Output: list of points forming the arc above the base
    base_dx = end[0] - start[0]
    base_dy = end[1] - start[1]
    base_length = math.hypot(base_dx, base_dy)
    # For a regular hexagon, the 'height' from flat to peak is hex_width/2 * sqrt(3)
    # But here, width is the distance from base to top-most point (center to vertex)
    # Let's find the center and radius
    # For regular hexagon, from flat base to peak: h = (sqrt(3)/2) * a, where a is the edge length
    # Our 'base' is 2/3rds of the rectangle
    # Let's solve for a: base = 2a
    a = base_length/2
    h = (math.sqrt(3)/2)*a
    scale = width/h
    a *= scale
    # Now recalc h
    h = (math.sqrt(3)/2)*a
    # Center of the arc is at (start.x + base_length/2, h)
    cx = start[0] + base_length/2
    cy = h
    # The base goes from (start) to (end). The three arc points are at angles 120, 90, 60 degrees from the center (down to base)
    pts = []
    for i in range(n_segments+1):
        theta = math.pi - (i * math.pi/3)  # 120deg to 60deg
        x = cx + a * math.cos(theta)
        y = cy + a * math.sin(theta)
        pts.append((x, y))
    return pts

# Semi-hexagon arc points
semihex_base_start = (0, 0)
semihex_base_end = (semihex_length, 0)
hexarc = hex_arc_pts(semihex_base_start, semihex_base_end, semihex_width, n_segments=3)

# Build the profile points (clockwise):
# Start at (0,0), follow hexarc, then (semihex_length,0), then rectangle right edge, then top edge, then left edge
profile = []
profile.append(rect_pts[0]) # (0,0)
profile.extend(hexarc) # arc points
profile.append(semihex_base_end) # (semihex_length, 0)
profile.append( (total_length, 0) )
profile.append( (total_length, rect_height) )
profile.append( (0, rect_height) )

# Build the wire and extrude
result = (
    cq.Workplane("XY")
    .polyline(profile)
    .close()
    .extrude(extrude_thickness)
)

# Export
result.val().exportStl("ToT.stl")