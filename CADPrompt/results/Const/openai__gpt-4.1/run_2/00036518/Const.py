import cadquery as cq
import math

# Step 1: Create the base cylinder
cyl_diameter = 0.375
cyl_height = 0.691189
cylinder = cq.Workplane("XY").circle(cyl_diameter/2).extrude(cyl_height)

# Step 2: Define the angled cutting plane via a slicing wedge
# Points:
# (A) base perimeter, theta=0, z=0
# (B) top perimeter, theta=0, z=height
# (C) top perimeter, theta=theta_c, z=height
#     where arc length from (B) == 0.208765
# (D) base perimeter, theta=pi, z=0

arc_length = 0.208765
radius = cyl_diameter/2
circumference = 2*math.pi*radius
# theta_c is the angle (in radians) where arc length = 0.208765
# arc_length = radius * delta_theta => delta_theta = arc_length/radius
if radius == 0:
    theta_c = 0
else:
    theta_c = arc_length / radius

# Coordinates for slicing profile (counter-clockwise):
# (A) base, theta=0, z=0
xA, yA, zA = radius, 0, 0
# (B) top, theta=0, z=height
xB, yB, zB = radius, 0, cyl_height
# (C) top, theta=theta_c, z=height
xC = radius * math.cos(theta_c)
yC = radius * math.sin(theta_c)
zC = cyl_height
# (D) base, theta=pi, z=0
xD = -radius
yD = 0
zD = 0

# For the wedge, we use a large box to cut the cylinder
# We'll define a polygon that sweeps beyond the cylinder to act as a cutting solid
# The cutting solid will be extruded along Y to cover the whole cylinder

# The profile is (A)->(B)->(C)->(D)->(A)
profile = [
    (xA, zA),     # (x, z) for (A) base, theta=0
    (xB, zB),     # (x, z) for (B) top, theta=0
    (xC, zC),     # (x, z) for (C) top, theta=theta_c
    (xD, zD),     # (x, z) for (D) base, theta=pi
]

# Extrude this polygon along Y both ways to ensure complete intersection
cut_length = cyl_diameter * 2  # plenty to cover the cylinder

# Build the slicing solid
slicing_solid = (
    cq.Workplane("XZ")
    .polyline(profile)
    .close()
    .extrude(cut_length, both=True)
)

# Step 3: Slice the cylinder, keep the major portion
# The correct portion is the intersection of the cylinder and the slicing_solid
result = cylinder.intersect(slicing_solid)

# Step 4: Rotate for final orientation (example: align sliced face to XY plane)
# For demonstration, rotate 0 deg about Y (no rotation needed unless specified)
# But if the user wants the cut face facing +X, rotate as needed
final_result = result.rotate((0, 0, 0), (0, 1, 0), 0)

# Step 5: Translate for final placement (no translation specified, so skip)
# If desired to place base at z=0, already satisfied

# Export
final_result.val().exportStl("Const.stl")