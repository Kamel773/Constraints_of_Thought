import cadquery as cq
import math

base_length = 1.19143
triangle_height = 0.85714
corner_rounding_inner_radius = 0.094286
corner_rounding_outer_radius = 0.214604 / 2  # = 0.107302
corner_hole_diameter = 0.094286
extrude_height = 0.085714
top_flat_height = 0.85714
top_cutout_width = 0.25
top_cutout_height = 0.06
base_center_hole_diameter = 0.12
base_center_hole_offset = 0.11

A = (-base_length / 2, 0)
B = (base_length / 2, 0)
C = (0, triangle_height)

def inward_bisector(p, v1, v2, d):
    a = (v1[0] - p[0], v1[1] - p[1])
    b = (v2[0] - p[0], v2[1] - p[1])
    la = math.hypot(*a)
    lb = math.hypot(*b)
    a = (a[0] / la, a[1] / la)
    b = (b[0] / lb, b[1] / lb)
    bis = ((a[0] + b[0]), (a[1] + b[1]))
    l = math.hypot(*bis)
    if l == 0:
        return p  # Can't bisect zero vector, return p
    bis = (bis[0]/l, bis[1]/l)
    return (p[0] + bis[0] * d, p[1] + bis[1] * d)

# Attempt to increase the outer rounding radius up to the maximum allowed by triangle geometry.
# Calculate the minimum distance from each vertex to the opposite side.
def point_to_line(pt, linept1, linept2):
    # Compute perpendicular distance from pt to line linept1-linept2
    x0, y0 = pt
    x1, y1 = linept1
    x2, y2 = linept2
    return abs((y2 - y1) * x0 - (x2 - x1) * y0 + x2*y1 - y2*x1) / math.hypot(x2-x1, y2-y1)  # <-- Fixed denominator

# The maximum fillet radius for a triangle corner is half the distance from the corner to the opposite side
max_RA = point_to_line(A, B, C) / 2.0
max_RB = point_to_line(B, A, C) / 2.0
max_RC = point_to_line(C, A, B) / 2.0

# Our chosen outer radius (0.107302) must not exceed the minimum of these
max_allowed_outer = min(max_RA, max_RB, max_RC) - 1e-5  # subtract a small epsilon for safety

# Clamp the radius if needed
corner_rounding_outer_radius = min(corner_rounding_outer_radius, max_allowed_outer)
if corner_rounding_outer_radius <= 0:
    raise ValueError('corner_rounding_outer_radius is not feasible for this triangle!')

A1 = inward_bisector(A, B, C, corner_rounding_outer_radius)
B1 = inward_bisector(B, A, C, corner_rounding_outer_radius)
C1 = (0, top_flat_height)

profile = (
    cq.Workplane('XY')
      .moveTo(*A1)
      .radiusArc(B1, corner_rounding_outer_radius)
      .lineTo(*C1)
      .lineTo(*A1)
      .close()
)
profile = profile.fillet(corner_rounding_inner_radius)

def hole_pos(p, v1, v2, d):
    a = (v1[0] - p[0], v1[1] - p[1])
    b = (v2[0] - p[0], v2[1] - p[1])
    la = math.hypot(*a)
    lb = math.hypot(*b)
    a = (a[0] / la, a[1] / la)
    b = (b[0] / lb, b[1] / lb)
    bis = ((a[0] + b[0]), (a[1] + b[1]))
    l = math.hypot(*bis)
    if l == 0:
        return p  # Can't bisect zero vector, return p
    bis = (bis[0]/l, bis[1]/l)
    return (p[0] + bis[0] * d, p[1] + bis[1] * d)

hA = hole_pos(A, B, C, 0.15)
hB = hole_pos(B, A, C, 0.15)
hC = hole_pos(C, A, B, 0.15)

profile = profile.pushPoints([hA, hB, hC]).hole(corner_hole_diameter)

solid = profile.extrude(extrude_height)
# Apply top cutout
solid = (
    solid.faces('>Y')
    .workplane(centerOption='CenterOfBoundBox')
    .rect(top_cutout_width, top_cutout_height, centered=True)
    .cutBlind(-extrude_height)
)
# Apply base center hole
solid = (
    solid.faces('>Z')
    .workplane()
    .center(0, base_center_hole_offset)
    .hole(base_center_hole_diameter)
)

result = solid
result.val().exportStl('CTP.stl')