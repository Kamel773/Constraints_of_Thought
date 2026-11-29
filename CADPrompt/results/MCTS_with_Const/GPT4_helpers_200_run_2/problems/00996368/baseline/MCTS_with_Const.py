import cadquery as cq

# Rectangle parameters
rect_width = 0.399631
rect_height = 0.091591

# Semi-hexagonal section parameters
semi_hex_length = (2/3) * rect_width  # 2/3 of rectangle's width
semi_hex_max_width = 0.188808

# Extrude height
extrude_height = 0.133054

# Start sketch on the XY plane
wp = cq.Workplane("XY")

# Base rectangle starts at (0,0), so lower left at (0,0)
rect_pts = [
    (0, 0),
    (rect_width, 0),
    (rect_width, rect_height),
    (0, rect_height)
]

# Attach semi-hexagonal section to bottom long edge, from (0,0) to (semi_hex_length,0)
# A semi-hexagon along this segment: three vertices make two straight segments and one point at the apex.
# The semi-hexagon will have its flat side coincident with the rectangle's lower edge,
# and the 'apexes' will extend out below the rectangle by semi_hex_max_width.

# For the semi-hexagon, we need 4 points: start, left-vertex, apex, right-vertex, end
# But to keep the profile continuous, we only need to add the 3 extra points for the semi-hexagon

# Compute auxiliary points
p0 = (0, 0)  # rectangle lower-left, semi-hex start
p1 = (semi_hex_length, 0)  # end of semi-hex segment along rectangle's lower edge

# The three points for the semi-hexagon, equally spaced along p0 to p1
hex_dx = semi_hex_length / 2
# The three lower points form an equilateral triangle shape (for a regular hexagon side):
# Place the 'apex' at the center, and two vertices at 1/3 and 2/3 along the bottom edge, all offset downward by semi_hex_max_width

# Left outer vertex
p2 = (semi_hex_length/6, -semi_hex_max_width)
# Apex (middle)
p3 = (semi_hex_length/2, -semi_hex_max_width)
# Right outer vertex
p4 = (5*semi_hex_length/6, -semi_hex_max_width)

# Now build the polyline for the full profile (start at top-left, go ccw)
profile = [
    (0, 0),  # lower-left (start)
    (semi_hex_length, 0),  # lower edge until end of semi-hex
    p4,  # right outer vertex
    p3,  # apex
    p2,  # left outer vertex
    (0, 0),  # close semi-hex to rectangle start
    (0, rect_height),  # up left edge
    (rect_width, rect_height),  # top edge
    (rect_width, 0),  # down right edge
    (0, 0)  # close profile
]

# Build the wire
result = wp.polyline(profile).close().extrude(extrude_height)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
