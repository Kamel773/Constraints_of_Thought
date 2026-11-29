import cadquery as cq
import math

# Step 1: Define rectangle dimensions
length = 0.75
width = 0.605769
thickness = 0.018035

# Step 2: Trapezium base and side parameters
trap_base = 0.375  # parallel base (attached to rectangle)
trap_side = 0.028846  # non-parallel equal sides
trap_base_angle_deg = 45  # degrees
trap_base_angle = math.radians(trap_base_angle_deg)

# Calculate the shorter base (top) of the trapezium
# Law of cosines for isosceles trapezium:
# Let top base = x
# The two equal sides (legs) at base angles meet the base at 45°, so:
# Each leg, when projected horizontally, covers d = trap_side * cos(45°)
# So, the top base x = base - 2 * d
proj = trap_side * math.cos(trap_base_angle)
trap_top = trap_base - 2 * proj

# Step 3: Define trapezium coordinates (relative to its base center at (0,0))
# Base points (attached to rectangle):
trap_left_base = (-trap_base / 2, 0)
trap_right_base = (trap_base / 2, 0)
# Top points:
trap_left_top = (-trap_top / 2, trap_side * math.sin(trap_base_angle))
trap_right_top = (trap_top / 2, trap_side * math.sin(trap_base_angle))

# Step 4: Place the rectangle and attach the trapezium
# We'll center the rectangle at (0,0)
# The bottom edge of the rectangle is at y = -width/2
# The base of the trapezium will be attached to this bottom edge.
# Offset trapezium slightly to the right (delta > 0), e.g., delta = trap_base / 6
center_offset = trap_base / 6

# Rectangle sketch
result = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(length, width)
)

# Trapezium placement:
# The base of the trapezium will align with the bottom edge of the rectangle (y = -width/2)
# To offset its center to the right, shift in +X by center_offset
trap_points = [
    (trap_left_base[0], trap_left_base[1]),
    (trap_right_base[0], trap_right_base[1]),
    (trap_right_top[0], trap_right_top[1]),
    (trap_left_top[0], trap_left_top[1]),
]
# Translate all points by (center_offset, -width/2)
trap_points_global = [
    (x + center_offset, y - width / 2) for (x, y) in trap_points
]

# Draw the trapezium on the same workplane
result = result.polyline(trap_points_global).close()

# Step 5: Extrude
solid = result.extrude(thickness)

# Export the result
solid.val().exportStl("Const.stl")