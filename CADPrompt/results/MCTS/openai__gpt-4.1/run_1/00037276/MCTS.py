import cadquery as cq
import math

# Parameters
d1 = 0.485133   # Diameter of large circle
d2 = 0.157385   # Diameter of small circle
extrude_width = 0.243343

total_length = 0.993343
r1 = d1 / 2
r2 = d2 / 2

# Calculate center-to-center distance
center_dist = total_length - (r1 + r2)  # = 0.993343 - (0.2425665 + 0.0786925)
# But per instructions, place centers about d1 apart (interpreted as 'separated by approximately d1'), but ensure tangency.
# We'll use the calculated center_dist for precise tangency.

# Position of circles: center1 at (0,0), center2 at (center_dist, 0)
center1 = (0, 0)
center2 = (center_dist, 0)

# Compute external tangent points
# Angle between centers

dx = center2[0] - center1[0]
dy = center2[1] - center1[1]
d = math.hypot(dx, dy)

# External tangent points:
# angle offset from the center line
angle_offset = math.acos((r1 - r2) / d)

# Direction between centers
theta = math.atan2(dy, dx)

# First tangent (upper)
phi1 = theta + angle_offset
# Second tangent (lower)
phi2 = theta - angle_offset

def polar_to_cartesian(center, radius, angle):
    return (
        center[0] + radius * math.cos(angle),
        center[1] + radius * math.sin(angle)
    )

# Large circle tangent points
pt1_big = polar_to_cartesian(center1, r1, phi1)
pt2_big = polar_to_cartesian(center1, r1, phi2)

# Small circle tangent points
pt1_small = polar_to_cartesian(center2, r2, phi1)
pt2_small = polar_to_cartesian(center2, r2, phi2)

# Build the 2D profile
sketch = (
    cq.Workplane('XY')
    # Draw arc on large circle from pt1_big to pt2_big (counterclockwise)
    .moveTo(*pt1_big)
    .threePointArc(center1, pt2_big)
    # Draw tangent line from pt2_big to pt2_small
    .lineTo(*pt2_small)
    # Draw arc on small circle from pt2_small to pt1_small (clockwise)
    .threePointArc(center2, pt1_small)
    # Draw tangent line from pt1_small back to pt1_big
    .lineTo(*pt1_big)
    .close()
)

# Extrude the closed profile
solid = sketch.extrude(extrude_width)

# Apply fillets to edges where tangent lines meet circles (external sharp corners)
# Find all vertical edges (along extrusion direction) at the junctions
# We'll apply a small fillet radius
fillet_radius = min(r1, r2) * 0.4
result = solid.edges('|Z').fillet(fillet_radius)

# Export to STL
result.val().exportStl("MCTS.stl")