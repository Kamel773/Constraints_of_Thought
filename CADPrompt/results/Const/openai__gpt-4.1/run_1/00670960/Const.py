import cadquery as cq
import math

# Step 1: Define parameters
rect_length = 0.75
rect_width = 0.605769
thickness = 0.018035

# Trapezium parameters
trap_base_long = 0.375  # length of base attached to rectangle
trap_side_len = 0.028846  # length of angled sides
trap_base_angle_deg = 45  # base angle in degrees
trap_base_angle_rad = math.radians(trap_base_angle_deg)

# Step 2: Compute trapezium geometry
# The two non-parallel sides attach at 45 deg to the base, so the other (short) base is calculated
# Let the bottom base be at y=0, left endpoint at (x0, y0), right at (x1, y0)
# The two short sides go up at 45 deg from both ends, each length trap_side_len
# Find the points:
# Left base point
x0, y0 = 0, 0
# Right base point
x1, y1 = trap_base_long, 0
# Left top point
x2 = x0 + trap_side_len * math.cos(trap_base_angle_rad)
y2 = y0 + trap_side_len * math.sin(trap_base_angle_rad)
# Right top point
x3 = x1 - trap_side_len * math.cos(trap_base_angle_rad)
y3 = y1 + trap_side_len * math.sin(trap_base_angle_rad)

# Step 3: Offset for asymmetric placement
delta_x = 0.03  # Slight offset (>0) to the right from center, value chosen for visible asymmetry
# Rectangle's lower edge (width) center is at (rect_length/2, 0)
rect_edge_center_x = rect_length / 2
trap_center_x = (x0 + x1 + x2 + x3) / 4
# The translation to apply:
trap_translate_x = rect_edge_center_x + delta_x - trap_base_long / 2
trap_translate_y = 0  # Attach flush to y=0 (bottom edge of rectangle)

# Step 4: Build 2D rectangle profile (on XY plane, lower left at (0,0))
plate = cq.Workplane("XY").rect(rect_length, rect_width)

# Step 5: Build 2D trapezium profile
trapezium_pts = [
    (x0, y0),
    (x1, y1),
    (x3, y3),
    (x2, y2)
]
# Apply translation for asymmetric placement
trapezium_pts = [
    (x + trap_translate_x, y + trap_translate_y)
    for (x, y) in trapezium_pts
]

# Step 6: Combine rectangle and trapezium sketches
profile = (
    plate
    .workplane(offset=0).polyline(trapezium_pts).close()
)

# Step 7: Extrude combined profile
solid = profile.extrude(thickness)

# Export STL
solid.val().exportStl("Const.stl")