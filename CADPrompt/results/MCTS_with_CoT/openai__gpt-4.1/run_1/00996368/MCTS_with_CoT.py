import cadquery as cq

# Rectangle dimensions
rect_width = 0.399631
rect_height = 0.091591

# Semi-hexagon parameters
semihex_length = (2/3) * rect_width  # 2/3 of the rectangle's length
semihex_width = 0.188808            # Maximum width (distance from rectangle edge)

# Extrusion height
extrude_height = 0.133054

# Start with the rectangle at origin (bottom left at (0,0))
wp = cq.Workplane("XY")

# Draw the rectangle
wp = wp.moveTo(0, 0).lineTo(rect_width, 0).lineTo(rect_width, rect_height).lineTo(0, rect_height).close()

# Attach the semi-hexagonal section to the bottom edge (y=0), starting at (0,0)
# The semi-hexagonal section is a half of a regular hexagon, attached along 2/3 of the rectangle's width.
# We'll construct it as three straight segments forming 120-degree turns, starting from (0,0) along x-axis.

# Calculate points for the semi-hexagonal section
start_x = 0
start_y = 0
end_x = semihex_length
end_y = 0

# The semi-hexagon will protrude below the rectangle (negative y-direction)
# The three vertices are:
#   P0: (start_x, start_y) -- already at (0,0)
#   P1: (start_x + semihex_length/2, -semihex_width)
#   P2: (end_x, start_y)

p0 = (start_x, start_y)
p1 = (start_x + semihex_length/2, -semihex_width)
p2 = (end_x, start_y)

# Build the profile: go from (0,0) along the bottom edge, draw the semi-hexagon, then continue along the rectangle
# We'll build the sequence of points as follows:
profile_points = [
    (0, 0),                        # Bottom-left
    (semihex_length, 0),           # End of semi-hex on the bottom edge
    (semihex_length/2, -semihex_width), # The vertex below
    (0, 0),                        # Back to start to close the semi-hex section
    (0, rect_height),              # Up left side
    (rect_width, rect_height),     # Top right
    (rect_width, 0)                # Down right side
]

# Start a new workplane to build the combined shape, using a Polyline for complex profile
result = cq.Workplane("XY").polyline([
    (0, 0),
    (semihex_length, 0),
    (semihex_length/2, -semihex_width),
    (0, 0),
    (0, rect_height),
    (rect_width, rect_height),
    (rect_width, 0),
    (semihex_length, 0)
]).close().extrude(extrude_height)

result.val().exportStl("MCTS_with_CoT.stl")