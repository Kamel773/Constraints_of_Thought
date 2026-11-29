import cadquery as cq
import math

# Step 1: Define diameters
DIAMETER_LARGE = 0.485133
DIAMETER_SMALL = 0.157385

# Step 2: Calculate radii
RADIUS_LARGE = DIAMETER_LARGE / 2
RADIUS_SMALL = DIAMETER_SMALL / 2

# Step 3: Calculate center-to-center separation
total_length = 0.993343
separation = total_length - (RADIUS_LARGE + RADIUS_SMALL)

# Step 4: Define centers
center_large = (0, 0)
center_small = (separation, 0)

# Step 5: Calculate tangent points
# For two circles aligned horizontally, the external tangents will be symmetric about the X-axis
# Compute the points on both circles where the tangents touch
# The vector between centers
dx = center_small[0] - center_large[0]
dy = center_small[1] - center_large[1]
d = math.hypot(dx, dy)

# Angle between centers
angle_centers = math.atan2(dy, dx)
# Angle offset for the tangents
angle_offset = math.acos((RADIUS_LARGE - RADIUS_SMALL) / d)

# Top tangent
angle_tangent1 = angle_centers + angle_offset
# Bottom tangent
angle_tangent2 = angle_centers - angle_offset

def point_on_circle(center, radius, angle):
    x = center[0] + radius * math.cos(angle)
    y = center[1] + radius * math.sin(angle)
    return (x, y)

# Tangent points on large circle
pt1_large = point_on_circle(center_large, RADIUS_LARGE, angle_tangent1)
pt2_large = point_on_circle(center_large, RADIUS_LARGE, angle_tangent2)
# Tangent points on small circle
pt1_small = point_on_circle(center_small, RADIUS_SMALL, angle_tangent1)
pt2_small = point_on_circle(center_small, RADIUS_SMALL, angle_tangent2)

# To draw arcs along the circles, we use threePointArc using a point ON the arc (control point), not 'center'.
# The correct usage is threePointArc(toPt, controlPt)

def arc_midpoint(p1, p2, center):
    # Find the midpoint of the arc between p1 and p2, assuming the arc is on the circle at 'center'
    angle1 = math.atan2(p1[1] - center[1], p1[0] - center[0])
    angle2 = math.atan2(p2[1] - center[1], p2[0] - center[0])
    # Ensure the arc is drawn the short way around
    if angle2 < angle1:
        angle1, angle2 = angle2, angle1
    angle_mid = (angle1 + angle2) / 2
    radius = math.hypot(p1[0] - center[0], p1[1] - center[1])
    x = center[0] + radius * math.cos(angle_mid)
    y = center[1] + radius * math.sin(angle_mid)
    return (x, y)

mid_large = arc_midpoint(pt1_large, pt2_large, center_large)
mid_small = arc_midpoint(pt2_small, pt1_small, center_small)

profile = (
    cq.Workplane("XY")
    .moveTo(*pt1_large)
    .threePointArc(mid_large, pt2_large)  # Arc on large circle
    .lineTo(*pt2_small)  # Tangent line to small circle
    .threePointArc(mid_small, pt1_small)  # Arc on small circle
    .lineTo(*pt1_large)  # Tangent line back to start
    .close()
)

solid = profile.extrude(0.243343)
solid.val().exportStl("Const.stl")