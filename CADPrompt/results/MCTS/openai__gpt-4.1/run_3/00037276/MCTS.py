import cadquery as cq
import math

# Parameters
diam_large = 0.485133
rad_large = diam_large / 2

diam_small = 0.157385
rad_small = diam_small / 2

total_length = 0.993343

# Distance between centers
distance = total_length - (rad_large + rad_small)

# Position: large circle at (0, 0), small at (distance, 0)
center1 = (0, 0)
center2 = (distance, 0)

# Find the tangent points between the two circles
# The external tangents will connect the circles and form the 'chain link' outline
# Compute angle between centers

dx = center2[0] - center1[0]
dy = center2[1] - center1[1]
d = math.hypot(dx, dy)

# External tangent angles
# alpha = arccos((r1 - r2) / d)
alpha = math.acos((rad_large - rad_small) / d)

# Angle from center1 to center2
theta = math.atan2(dy, dx)

# Tangent points on large circle
angle1a = theta + alpha
angle1b = theta - alpha
pt1a = (center1[0] + rad_large * math.cos(angle1a), center1[1] + rad_large * math.sin(angle1a))
pt1b = (center1[0] + rad_large * math.cos(angle1b), center1[1] + rad_large * math.sin(angle1b))

# Tangent points on small circle
angle2a = theta + alpha
angle2b = theta - alpha
pt2a = (center2[0] + rad_small * math.cos(angle2a), center2[1] + rad_small * math.sin(angle2a))
pt2b = (center2[0] + rad_small * math.cos(angle2b), center2[1] + rad_small * math.sin(angle2b))

# Construct the chain link profile using a wire
sketch = (
    cq.Workplane("XY")
    # Draw arc on large circle from pt1a to pt1b (counterclockwise)
    .moveTo(*pt1a)
    .radiusArc(pt1b, rad_large)
    # Draw tangent line from large to small circle
    .lineTo(*pt2b)
    # Draw arc on small circle from pt2b to pt2a (counterclockwise)
    .radiusArc(pt2a, rad_small)
    # Draw tangent line back to the start
    .lineTo(*pt1a)
)

# Extrude the closed profile
width = 0.243343
result = sketch.close().extrude(width)

# Export as STL
result.val().exportStl("MCTS.stl")