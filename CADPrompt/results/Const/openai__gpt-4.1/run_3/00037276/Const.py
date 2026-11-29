import cadquery as cq
import math

# Step 1: Define the diameter of the large circle
diam_large = 0.485133
radius_large = diam_large / 2

# Step 2: Define the diameter of the small circle
diam_small = 0.157385
radius_small = diam_small / 2

# Step 3: Calculate the separation between the centers
chain_length = 0.993343
center_distance = chain_length - (radius_large + radius_small)

# Step 4 & 5: Place large circle at origin, small circle to the right
offset_x = center_distance
center_large = (0, 0)
center_small = (offset_x, 0)

# Step 6: Compute tangent points between two circles (external tangents)
def external_tangent_points(c1, r1, c2, r2):
    # Compute external tangents between two circles
    # Returns list of ((pt1_on_c1), (pt2_on_c2)) tuples, for both tangents
    (x1, y1) = c1
    (x2, y2) = c2
    dx = x2 - x1
    dy = y2 - y1
    d = math.hypot(dx, dy)
    if d == 0:
        raise ValueError('Centers cannot be coincident')
    # Angle between centers
    angle = math.atan2(dy, dx)
    # Angle offset for tangent
    alpha = math.acos((r1 - r2) / d)
    points = []
    for sign in [+1, -1]:
        theta = angle + sign * alpha
        # Point on large circle
        xA = x1 + r1 * math.cos(theta)
        yA = y1 + r1 * math.sin(theta)
        # Point on small circle
        xB = x2 + r2 * math.cos(theta)
        yB = y2 + r2 * math.sin(theta)
        points.append(((xA, yA), (xB, yB)))
    return points  # [(large1, small1), (large2, small2)]

# Step 7: Get tangent points for both external tangents
tangents = external_tangent_points(center_large, radius_large, center_small, radius_small)
# Unpack tangent points
# Each element: ((xA, yA), (xB, yB))
((A1x, A1y), (B1x, B1y)) = tangents[0]  # Upper tangent
((A2x, A2y), (B2x, B2y)) = tangents[1]  # Lower tangent

# Step 8: Build the closed 2D profile
sketch = (
    cq.Workplane("XY")
    # Move to first tangent on large circle
    .moveTo(A1x, A1y)
    # Draw arc on large circle from A1 to A2 (counterclockwise)
    .radiusArc((A2x, A2y), -radius_large)
    # Draw tangent line to small circle (A2 -> B2)
    .lineTo(B2x, B2y)
    # Arc on small circle from B2 to B1 (counterclockwise)
    .radiusArc((B1x, B1y), -radius_small)
    # Tangent line back to large circle (B1 -> A1)
    .lineTo(A1x, A1y)
    .close()
)

# Step 9: Extrude to get 3D object
thickness = 0.243343
result = sketch.extrude(thickness)

# Export as STL
result.val().exportStl("Const.stl")