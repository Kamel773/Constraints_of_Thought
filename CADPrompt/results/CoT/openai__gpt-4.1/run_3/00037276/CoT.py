import cadquery as cq
import math

# Parameters
d1 = 0.485133  # Diameter of large circle
d2 = 0.157385  # Diameter of small circle
r1 = d1 / 2
r2 = d2 / 2
length = 0.993343  # Total chain length
extrude_width = 0.243343

# Separation between circle centers
center_distance = length - (r1 + r2)

# Start a 2D workplane
sketch = cq.Workplane('XY')

# Positions of centers, place large at origin, small at (center_distance, 0)
center1 = (0, 0)
center2 = (center_distance, 0)

# Compute direction vector
vec = (center2[0] - center1[0], center2[1] - center1[1])
dist = math.hypot(*vec)
angle_between_centers = math.atan2(vec[1], vec[0])

# Compute the tangent points
# The tangents will be symmetric above and below the center axis
d = dist
r_big = r1
r_small = r2

# External tangents
if d == 0 or r_big == r_small:
    raise ValueError('Circles must be separated and of different radii for tangents.')

delta_r = r_big - r_small
l = math.sqrt(d**2 - delta_r**2)
# Angle from center line to tangent
alpha = math.acos(delta_r / d)

# Tangent points on big circle
angle_tangent1 = angle_between_centers + alpha
angle_tangent2 = angle_between_centers - alpha

t1_big = (center1[0] + r_big * math.cos(angle_tangent1),
           center1[1] + r_big * math.sin(angle_tangent1))
t2_big = (center1[0] + r_big * math.cos(angle_tangent2),
           center1[1] + r_big * math.sin(angle_tangent2))

# Tangent points on small circle
# These are offset by the same angle but on the small circle, in the same direction
angle_to_small_tangent1 = angle_between_centers + alpha
angle_to_small_tangent2 = angle_between_centers - alpha

t1_small = (center2[0] + r_small * math.cos(angle_to_small_tangent1),
             center2[1] + r_small * math.sin(angle_to_small_tangent1))
t2_small = (center2[0] + r_small * math.cos(angle_to_small_tangent2),
             center2[1] + r_small * math.sin(angle_to_small_tangent2))

# Draw the closed chain shape
result = (
    sketch
    # Move to first tangent on big circle
    .moveTo(*t1_big)
    # Draw arc around large circle from t1_big to t2_big
    .threePointArc(center1, t2_big)
    # Draw tangent line to small circle (t2_big to t2_small)
    .lineTo(*t2_small)
    # Draw arc around small circle from t2_small to t1_small
    .threePointArc(center2, t1_small)
    # Draw tangent line back to t1_big
    .lineTo(*t1_big)
    # Close and extrude
    .close()
    .extrude(extrude_width)
)

# Export as STL
result.val().exportStl("CoT.stl")