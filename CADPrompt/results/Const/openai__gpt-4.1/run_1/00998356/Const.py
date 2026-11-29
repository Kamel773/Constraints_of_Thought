import cadquery as cq
import math

# Parameters
base = 1.19143
height = 0.85714
thickness = 0.085714
fillet_inner = 0.094286
fillet_outer = 0.214604
hole_diameter = 0.094286

# Calculate triangle points (isosceles, base centered at y=0)
p1 = (-base/2, 0)
p2 = (base/2, 0)
p3 = (0, height)

# Flat top position (trim top vertex with a line parallel to the base)
flat_top_y = 0.76  # Should be < height to intersect sides

# To get the intersection points with the triangle sides:
def line_intersection(pA, pB, y):
    """Find x where line through pA->pB crosses y=flat_top_y"""
    (x1, y1), (x2, y2) = pA, pB
    if y2 - y1 == 0:
        return None  # parallel
    t = (y - y1) / (y2 - y1)
    if not (0 <= t <= 1):
        return None  # intersection not within segment
    x = x1 + t * (x2 - x1)
    return (x, y)

# Ensure flat_top_y is inside triangle
if not (0 < flat_top_y < height):
    raise ValueError("flat_top_y must be within the triangle height.")

top_left = line_intersection(p1, p3, flat_top_y)  # On left side
top_right = line_intersection(p2, p3, flat_top_y)  # On right side

# Make sure that top_left and top_right exist:
if top_left is None or top_right is None:
    raise ValueError("Could not find flat top intersection points.")

def as_2d_tuple(pt):
    return (float(pt[0]), float(pt[1]))

# Counterclockwise points
profile_pts = [
    as_2d_tuple(p1),  # 0
    as_2d_tuple(p2),  # 1
    as_2d_tuple(top_right),  # 2
    as_2d_tuple(top_left)  # 3
]

# Remove duplicate points if any
def dedup(seq):
    out = []
    for pt in seq:
        if not out or (abs(pt[0] - out[-1][0]) > 1e-7 or abs(pt[1] - out[-1][1]) > 1e-7):
            out.append(pt)
    if (abs(out[0][0] - out[-1][0]) < 1e-7 and abs(out[0][1] - out[-1][1]) < 1e-7):
        out.pop()
    return out
profile_pts = dedup(profile_pts)

# Build the profile
profile = (
    cq.Workplane("XY")
    .polyline(profile_pts)
    .close()
)

# Apply fillets to lower two corners (indices 0 and 1)
# Check the number of vertices to avoid out-of-bounds
num_pts = len(profile_pts)
fillet_indices = [i for i in (0,1) if i < num_pts]
profile = profile.fillet2D(fillet_outer, fillet_indices)

# Add holes near the three corners. Offset inward a little to avoid edge issues.
hole_offset = 0.09
hole_positions = []
# For bottom left (p1):
angle1 = math.atan2(p3[1]-p1[1], p3[0]-p1[0])
angle2 = math.atan2(p2[1]-p1[1], p2[0]-p1[0])
avg_angle = (angle1 + angle2) / 2
hole1 = (p1[0] + hole_offset * math.cos(avg_angle), p1[1] + hole_offset * math.sin(avg_angle))
# For bottom right (p2):
angle1 = math.atan2(p3[1]-p2[1], p3[0]-p2[0])
angle2 = math.atan2(p1[1]-p2[1], p1[0]-p2[0])
avg_angle = (angle1 + angle2) / 2
hole2 = (p2[0] + hole_offset * math.cos(avg_angle), p2[1] + hole_offset * math.sin(avg_angle))
# For top left (top_left) - use top_left and top_right for holes at the new top
top_mid = ((top_left[0] + top_right[0]) / 2, flat_top_y)
angle1 = math.atan2(p1[1]-top_mid[1], p1[0]-top_mid[0])
angle2 = math.atan2(p2[1]-top_mid[1], p2[0]-top_mid[0])
avg_angle = (angle1 + angle2) / 2
hole3 = (top_mid[0] + hole_offset * math.cos(avg_angle), top_mid[1] + hole_offset * math.sin(avg_angle))
hole_positions = [hole1, hole2, hole3]

# Extrude
solid = profile.extrude(thickness)

# Cut holes (use .faces("<Z[1]"), which is bottom after extrusion)
for (hx, hy) in hole_positions:
    solid = solid.faces("<Z[1]").workplane(origin=(0,0,0)).center(hx, hy).hole(hole_diameter)

# Cut a rectangular section from the flat top edge
rect_cut_width = 0.3  # Example width
rect_cut_height = 0.14  # Example height
rect_cut_x = 0  # Centered
rect_cut_y = flat_top_y - rect_cut_height / 2
solid = (
    solid.cut(
        cq.Workplane("XY")
        .center(rect_cut_x, rect_cut_y)
        .rect(rect_cut_width, rect_cut_height)
        .extrude(thickness + 0.01)
    )
)

# Cut a cylindrical hole near the base center
base_mid = (0, 0)
hole_near_base_offset = 0.16  # Move slightly up from the base
hole_cyl_center = (base_mid[0], base_mid[1] + hole_near_base_offset)
hole_cyl_diameter = 0.14
solid = solid.faces("<Z[1]").workplane(origin=(0,0,0)).center(*hole_cyl_center).hole(hole_cyl_diameter)

# Final alignment (e.g., rotate 180 deg about X)
final = solid.rotate((0,0,0),(1,0,0),180)

# Export
final.val().exportStl("Const.stl")