import cadquery as cq
import math

# Step 1: Define diameters
large_diameter = 0.485133
small_diameter = 0.157385
large_radius = large_diameter / 2
small_radius = small_diameter / 2

total_length = 0.993343
extrude_width = 0.243343

# Step 2: Position large circle at origin
large_center = (0, 0)

# Step 3: Compute separation between centers
center_distance = total_length - (large_radius + small_radius)

# Step 4: Place small circle along X-axis
small_center = (center_distance, 0)

# Step 5: Compute external tangent points
# The two external tangents between circles
# See: https://math.stackexchange.com/questions/2248617/how-do-i-find-the-equations-of-the-tangents-to-two-circles

def get_external_tangent_points(c1, r1, c2, r2):
    (x1, y1) = c1
    (x2, y2) = c2
    d = math.hypot(x2 - x1, y2 - y1)
    if d == 0:
        raise ValueError("Circle centers coincide; no tangents.")
    # Angle between centers
    theta = math.atan2(y2 - y1, x2 - x1)
    # Angle for external tangents
    alpha = math.acos((r1 - r2) / d)
    points = []
    for sign in [+1, -1]:
        # Tangent angle
        t = theta + sign * alpha
        # Large circle tangent point
        tx1 = x1 + r1 * math.cos(t)
        ty1 = y1 + r1 * math.sin(t)
        # Small circle tangent point
        tx2 = x2 + r2 * math.cos(t)
        ty2 = y2 + r2 * math.sin(t)
        points.append(((tx1, ty1), (tx2, ty2)))
    return points

# Two tangent pairs: each is ((p1_on_large), (p2_on_small))
tangent_pairs = get_external_tangent_points(large_center, large_radius, small_center, small_radius)

# Step 6: Build the profile
sketch = (
    cq.Workplane("XY")
    # Draw large arc from one tangent point to the other
    .moveTo(*tangent_pairs[0][0])
    .radiusArc(large_center, large_radius)
    .radiusArc(tangent_pairs[1][0], large_radius)
    # Draw tangent line to small circle
    .lineTo(*tangent_pairs[1][1])
    # Draw small arc
    .radiusArc(small_center, small_radius)
    .radiusArc(tangent_pairs[0][1], small_radius)
    # Draw tangent line back to starting point
    .lineTo(*tangent_pairs[0][0])
    .close()
)

# Step 7: Extrude
result = sketch.extrude(extrude_width)

# Export STL
result.val().exportStl("Const.stl")