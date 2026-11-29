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
d = center_dist
diff_r = r1 - r2
if d == 0 or abs(diff_r) > d:
    raise ValueError("Impossible to draw tangents between these circles with given centers.")

# Angle between line connecting centers and tangent points
angle = math.acos((r1 - r2) / d)

# Tangent points
# First tangent (top)
x1_top = r1 * math.sin(angle)
y1_top = r1 * math.cos(angle)
x2_top = center_dist + (-r2) * math.sin(angle)
y2_top = r2 * math.cos(angle)

# Second tangent (bottom)
x1_bot = -r1 * math.sin(angle)
y1_bot = r1 * math.cos(angle)
x2_bot = center_dist + r2 * math.sin(angle)
y2_bot = r2 * math.cos(angle)

# Create 2D profile for the chain link
s = cq.Workplane("XY")
s = s.moveTo(x1_top, y1_top)
s = s.radiusArc((x1_bot, y1_bot), -r1)
s = s.lineTo(x2_bot, y2_bot)
s = s.radiusArc((x2_top, y2_top), -r2)
s = s.lineTo(x1_top, y1_top)
s = s.close()

# Extrude to 3D
result = s.extrude(extrude_width)
result.val().exportStl("MCTS_with_Const.stl")
