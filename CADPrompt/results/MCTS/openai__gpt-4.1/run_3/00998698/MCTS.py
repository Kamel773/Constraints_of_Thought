import cadquery as cq
import math

# Dimensions
rect_length = 0.5
rect_width = 0.433013
extrude_height = 0.125
hex_diameter = 0.5
hex_radius = hex_diameter / 2
leg_extrude = 0.75

# Calculate triangle cut size to create a regular octagon from rectangle
# The octagon is formed by cutting equal right triangles from each corner
a = rect_length
b = rect_width
# For a rectangle of size a x b, the cut size 't' for a regular octagon is:
t = (a + b - math.sqrt((a + b) ** 2 - 4 * a * b / (1 + math.sqrt(2)))) / 2

# Start with rectangle
# (Bug fix: extrude height must be >0)
desk = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(extrude_height)
)

# Create cut triangles at corners
# The rectangle corners are at (+/-a/2, +/-b/2)
# Triangles are right-angle, with legs of length t
# Note: Polyline and twistExtrude must be done per triangle in each corner
triangles = (
    cq.Workplane("XY")
    .pushPoints([
        ( a/2,  b/2),
        (-a/2,  b/2),
        (-a/2, -b/2),
        ( a/2, -b/2)
    ])
    .polyline([(0, 0), (-t, 0), (0, -t)])
    .close()
    .extrude(extrude_height*2)  # Make sure cut goes through desk
)

# Subtract triangles from rectangle
octagon = desk.cut(triangles)

# Prepare to add hexagonal legs
# Find the center points for the legs
# We'll place them at the centers of the two shorter (width) sides
side_offset = (rect_length - 2 * t) / 2
# The centers of these sides are at (0, +y) and (0, -y)
y_leg = (rect_width / 2) - (t / 2)

# Draw and extrude hexagonal legs on both ends
legs = (
    cq.Workplane("XY")
    .workplane(offset=extrude_height) # on top face
    .pushPoints([(0, y_leg), (0, -y_leg)])
    .polygon(6, hex_diameter)
    .extrude(leg_extrude)
)

# Combine desktop and legs
result = octagon.union(legs)

# Export to STL
result.val().exportStl("MCTS.stl")