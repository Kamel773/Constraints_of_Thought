import cadquery as cq
import math

# Parameters
d_large = 0.485133  # Large circle diameter
d_small = 0.157385  # Small circle diameter
length = 0.993343   # Total chain 'length'
width = 0.243343    # Extrusion width

r_large = d_large / 2
r_small = d_small / 2

dx = length - (r_large + r_small)  # Center-to-center horizontal distance

# Place large circle at origin, small circle at (dx, 0)
p1 = (0, 0)
p2 = (dx, 0)

# Determine the angle between the centers for tangents
# External tangents angle
angle = math.acos((r_large - r_small) / dx)

# Compute tangent points on both circles
# First tangent (upper)

theta = angle

# On large circle
x1 = p1[0] + r_large * math.sin(theta)
y1 = p1[1] + r_large * math.cos(theta)
# On small circle
x2 = p2[0] + r_small * math.sin(theta)
y2 = p2[1] + r_small * math.cos(theta)

# Second tangent (lower)

theta = -angle

x3 = p2[0] + r_small * math.sin(theta)
y3 = p2[1] + r_small * math.cos(theta)
x4 = p1[0] + r_large * math.sin(theta)
y4 = p1[1] + r_large * math.cos(theta)

# Start sketching
result = (
    cq.Workplane("XY")
    # Draw arc on large circle (between y1 -> y4, counter-clockwise)
    .moveTo(x1, y1)
    .radiusArc((x4, y4), r_large)
    # Draw tangent line to small circle (lower)
    .lineTo(x3, y3)
    # Arc around small circle (from y3 -> y2, counter-clockwise)
    .radiusArc((x2, y2), r_small)
    # Line back to start (upper tangent)
    .lineTo(x1, y1)
    .close()
    .extrude(width)
)

# Export as STL
result.val().exportStl("ToT.stl")