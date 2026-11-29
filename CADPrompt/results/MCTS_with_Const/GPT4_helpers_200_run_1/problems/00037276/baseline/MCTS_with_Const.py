import cadquery as cq
import math

# Parameters
large_dia = 0.485133
small_dia = 0.157385
extrude_width = 0.243343
total_length = 0.993343

# Radii
r1 = large_dia / 2.0
r2 = small_dia / 2.0

# Center-to-center distance between circles
center_dist = total_length - (r1 + r2)

# Place large circle at (0, 0), small circle at (center_dist, 0)
# Calculate the external tangents between the two circles
# For externally tangent lines, the offset is (r1 - r2)
d = center_dist
diff_r = r1 - r2
if d == 0 or abs(diff_r) > d:
    raise ValueError("Impossible to draw tangents between these circles with given centers.")

# Angle between line connecting centers and tangent points
angle = math.acos((r1 - r2) / d)

# First tangent (top)
# Large circle tangent point
x1_top = r1 * math.sin(angle)
y1_top = r1 * math.cos(angle)
# Small circle tangent point
x2_top = center_dist + (-r2) * math.sin(angle)
y2_top = r2 * math.cos(angle)

# Second tangent (bottom)
# Large circle tangent point
x1_bot = -r1 * math.sin(angle)
y1_bot = r1 * math.cos(angle)
# Small circle tangent point
x2_bot = center_dist + r2 * math.sin(angle)
y2_bot = r2 * math.cos(angle)

# Make 2D chain-like profile
s = cq.Workplane("XY")
# Move to first tangent point on large circle
defl = s.moveTo(x1_top, y1_top)
# Draw arc on large circle (from top to bottom tangent)
defl = defl.radiusArc((x1_bot, y1_bot), -r1)
# Draw tangent line to small circle
defl = defl.lineTo(x2_bot, y2_bot)
# Draw arc on small circle (from bottom to top tangent)
defl = defl.radiusArc((x2_top, y2_top), -r2)
# Draw tangent line back to large circle
defl = defl.lineTo(x1_top, y1_top)

# Close and extrude
result = defl.close().extrude(extrude_width)
result.val().exportStl("MCTS_with_Const.stl")