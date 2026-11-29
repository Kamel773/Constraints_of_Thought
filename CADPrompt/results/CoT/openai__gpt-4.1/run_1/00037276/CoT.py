import cadquery as cq
import math

# Parameters
d_large = 0.485133  # diameter of large circle
r_large = d_large / 2

d_small = 0.157385  # diameter of small circle
r_small = d_small / 2

total_length = 0.993343
extrude_width = 0.243343

# Calculate center-to-center distance between circles
# The circles are separated by approximately the diameter of the larger circle, per description.
# But the distance between centers is:
# center_distance = total_length - (r_large + r_small)
center_distance = total_length - (r_large + r_small)

# Place large circle at origin (0, 0), small circle at (center_distance, 0)
large_center = (0, 0)
small_center = (center_distance, 0)

# Calculate tangent points
# The external tangents connect the circles; since both circles are aligned horizontally, tangents are symmetric about the x-axis.

d = center_distance
r1 = r_large
r2 = r_small

# Angle for external tangent
angle = math.acos((r1 - r2) / d)

# Points on large circle
theta = angle
x1_top = large_center[0] + r1 * math.sin(theta)
y1_top = large_center[1] + r1 * math.cos(theta)

x1_bot = large_center[0] - r1 * math.sin(theta)
y1_bot = large_center[1] + r1 * math.cos(theta)

# Points on small circle
x2_top = small_center[0] + r2 * math.sin(theta)
y2_top = small_center[1] + r2 * math.cos(theta)

x2_bot = small_center[0] - r2 * math.sin(theta)
y2_bot = small_center[1] + r2 * math.cos(theta)

# Build the 2D profile
result = (
    cq.Workplane("XY")
    # Move to top tangent point on large circle
    .moveTo(x1_top, y1_top)
    # Draw arc (large circle) from top to bottom tangent point
    .threePointArc((large_center[0] - r1, large_center[1]), (x1_bot, y1_bot))
    # Draw tangent line from bottom of large to bottom of small
    .lineTo(x2_bot, y2_bot)
    # Draw arc (small circle) from bottom to top tangent point
    .threePointArc((small_center[0] + r2, small_center[1]), (x2_top, y2_top))
    # Draw tangent line from top of small to top of large (close)
    .close()
    # Extrude
    .extrude(extrude_width)
)

# Export
result.val().exportStl("CoT.stl")
