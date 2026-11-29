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
# The circles are separated by (total_length - (r1 + r2))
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

# Direction from large to small circle is along +X
# Find tangent points on both circles (top and bottom tangents)
# Top tangent (above the X axis)
x1_top = r1 * math.cos(angle)
y1_top = r1 * math.sin(angle)

x2_top = center_dist + (-r2) * math.cos(angle)
y2_top = r2 * math.sin(angle)

# Bottom tangent (below the X axis)
x1_bot = r1 * math.cos(-angle)
y1_bot = r1 * math.sin(-angle)

x2_bot = center_dist + (-r2) * math.cos(-angle)
y2_bot = r2 * math.sin(-angle)

# Create the profile: large arc -> tangent line -> small arc -> tangent line (closed)
s = cq.Workplane("XY")
s = s.moveTo(x1_top, y1_top)
# Arc on large circle from top tangent to bottom tangent (counterclockwise)
s = s.radiusArc((x1_bot, y1_bot), r1)
# Tangent line from large circle to small circle (bottom)
s = s.lineTo(x2_bot, y2_bot)
# Arc on small circle from bottom tangent to top tangent (clockwise)
s = s.radiusArc((x2_top, y2_top), -r2)
# Tangent line from small circle back to large circle (top)
s = s.lineTo(x1_top, y1_top)
# Close profile, extrude
result = s.close().extrude(extrude_width)
result.val().exportStl("MCTS_with_Const.stl")
