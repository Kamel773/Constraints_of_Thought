import cadquery as cq
import math

base = 1.19143
height = 0.85714
fillet_outer_diameter = 0.214604
fillet_radius = fillet_outer_diameter / 2
hole_diameter = 0.094286
extrude_height = 0.085714
half_base = base / 2
p1 = (-half_base, 0)
p2 = (half_base, 0)
p3 = (0, height)
flat_top_height = height - 0.085714

def flat_top_triangle_wf(base, height, flat_top_height):
    # Cut the top at y = flat_top_height
    hb = base / 2
    # Find the x-coordinates where the cut line y=flat_top_height meets the triangle sides
    # Equation of side from (x1,y1) to (x2,y2):
    # y = m (x - x1) + y1  => x = (y - y1)/m + x1
    # Left side: (p1)-(p3)
    m_left = (p3[1] - p1[1]) / (p3[0] - p1[0])  # (height-0)/(0+hb) = height/hb
    x_left = (flat_top_height - p1[1]) / m_left + p1[0]
    # Right side: (p2)-(p3)
    m_right = (p3[1] - p2[1]) / (p3[0] - p2[0])  # (height-0)/(0-hb) = -height/hb
    x_right = (flat_top_height - p2[1]) / m_right + p2[0]
    pts = [p1, p2, (x_right, flat_top_height), (x_left, flat_top_height)]
    return pts

# Create triangle with flat top
triangle_pts = flat_top_triangle_wf(base, height, flat_top_height)
triangle = (
    cq.Workplane("XY")
    .polyline(triangle_pts)
    .close()
    .extrude(extrude_height)
)
# Apply fillets to the two bottom corners only
# Identify the vertices at base (y==0)
base_corners = [p for p in triangle_pts if abs(p[1]) < 1e-5]
# Fillet bottom corners
triangle = triangle.edges("|Z and (<X or >X) and <Y").fillet(fillet_radius)
# Place small holes near each corner
# For bottom corners: offset along the angle bisector
angle_from_base = math.atan2(height, half_base)
offset = fillet_radius + 0.025
hole1 = (p1[0] + offset*math.cos(angle_from_base), p1[1] + offset*math.sin(angle_from_base))
hole2 = (p2[0] - offset*math.cos(angle_from_base), p2[1] + offset*math.sin(angle_from_base))
# For top (flat) edge, place hole near left or right of flat segment (centered)
x_flat_center = (triangle_pts[2][0] + triangle_pts[3][0])/2
y_flat = flat_top_height - offset
hole3 = (x_flat_center, y_flat)
holes = [hole1, hole2, hole3]
for hx, hy in holes:
    triangle = triangle.faces("<Z").workplane().pushPoints([(hx, hy)]).hole(hole_diameter)
result = triangle
# Cut a rectangular section from the top flat edge
rect_width = 0.25
rect_height = 0.12
rect_center_y = flat_top_height - rect_height/2
result = result.cut(
    cq.Workplane("XY").center(0, rect_center_y).rect(rect_width, rect_height).extrude(extrude_height + 0.02)
)
# Cut a cylindrical hole near the base center
base_hole_offset = 0.14
base_hole_center = (0, base_hole_offset)
base_hole_diameter = 0.13
result = result.cut(
    cq.Workplane("XY").center(base_hole_center[0], base_hole_center[1]).circle(base_hole_diameter/2).extrude(extrude_height + 0.02)
)
# Rotate and translate as required
result = result.rotate((0,0,0),(1,0,0),180)
result.val().exportStl("MCTS_with_Const.stl")
