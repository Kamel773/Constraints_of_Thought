import cadquery as cq
import math

# --- Parameters ---
base_length = 1.19143
height = 0.85714
thickness = 0.085714
bottom_fillet_radius = 0.094286
bottom_fillet_outer_diameter = 0.214604
top_flat_height = 0.85714  # height from base to flat edge
hole_diameter = 0.094286
# Minimal clearance for holes from corners (set slightly inwards)
hole_offset_from_corner = 0.12  # adjust as needed, must be > fillet radius
# Rectangle cut parameters
rect_cut_width = 0.6 * base_length
rect_cut_depth = 0.13  # how deep it cuts from the top flat edge
# Cylindrical hole at base
base_hole_diameter = 0.15  # custom, adjust as needed
base_hole_offset = 0.11  # offset up from base edge
# Final rotation/translation (customize as needed)
final_rotation = (0, 0, 0)  # (x, y, z) degrees
final_translation = (0, 0, 0)  # (x, y, z)

# --- Helper for triangle points ---
half_base = base_length / 2
bl = (-half_base, 0)  # bottom left
br = (half_base, 0)   # bottom right
top = (0, height)     # top vertex

# Step 1: Sketch isosceles triangle
triangle_pts = [bl, br, top]

sk = (
    cq.Workplane('XY')
    .polyline([bl, br, top, bl])
    .close()
)

# Step 2: Fillet bottom corners
# Use vertices().filter() chain, not a list argument
sk = sk.vertices().filter(lambda v: (
    cq.Vector(v.X, v.Y).almostEquals(cq.Vector(bl[0], bl[1]), 1e-6)
)).fillet(bottom_fillet_radius)
sk = sk.vertices().filter(lambda v: (
    cq.Vector(v.X, v.Y).almostEquals(cq.Vector(br[0], br[1]), 1e-6)
)).fillet(bottom_fillet_radius)

# Step 3: Trim top vertex to create flat edge
# The flat is at height = top_flat_height
# Find where triangle's left and right edges cross y = top_flat_height
# The triangle sides are bl->top and br->top

def edge_at_y(p1, p2, y):
    # Returns x at given y between p1 and p2
    if p1[1] == p2[1]:
        return None
    x = p1[0] + (y - p1[1]) * (p2[0] - p1[0]) / (p2[1] - p1[1])
    return x

flat_left_x = edge_at_y(bl, top, top_flat_height)
flat_right_x = edge_at_y(br, top, top_flat_height)
flat_left = (flat_left_x, top_flat_height)
flat_right = (flat_right_x, top_flat_height)

# Replace upper triangle tip with flat
flat_triangle_pts = [bl, br, flat_right, flat_left, bl]

sk = cq.Workplane('XY').polyline(flat_triangle_pts).close()
# Re-apply fillet (since we redrew the shape)
sk = sk.vertices().filter(lambda v: (
    cq.Vector(v.X, v.Y).almostEquals(cq.Vector(bl[0], bl[1]), 1e-6)
)).fillet(bottom_fillet_radius)
sk = sk.vertices().filter(lambda v: (
    cq.Vector(v.X, v.Y).almostEquals(cq.Vector(br[0], br[1]), 1e-6)
)).fillet(bottom_fillet_radius)

# Step 4: Add holes at each (trimmed) corner
# Corners are bl, br, flat_left, flat_right
corner_pts = [bl, br, flat_left, flat_right]
hole_offset = hole_offset_from_corner

# For each corner, move slightly inward along the bisector for clearance

def offset_hole_from_corner(pt, neighbors, offset):
    # pt: current corner
    # neighbors: (prev, next) points in polygon
    v1 = (pt[0] - neighbors[0][0], pt[1] - neighbors[0][1])
    v2 = (pt[0] - neighbors[1][0], pt[1] - neighbors[1][1])
    # Normalize
    def norm(v):
        l = math.hypot(*v)
        return (v[0]/l, v[1]/l)
    nv1 = norm(v1)
    nv2 = norm(v2)
    # Bisector direction
    bis = (nv1[0] + nv2[0], nv1[1] + nv2[1])
    bis_len = math.hypot(*bis)
    if bis_len == 0:  # degenerate, just use nv1
        bis = nv1
        bis_len = math.hypot(*bis)
    bis = (bis[0]/bis_len, bis[1]/bis_len)
    # Move inward
    hx = pt[0] + bis[0]*offset
    hy = pt[1] + bis[1]*offset
    return (hx, hy)

n_corners = len(corner_pts)
hole_centers = []
for i, pt in enumerate(corner_pts):
    prev_pt = corner_pts[(i-1)%n_corners]
    next_pt = corner_pts[(i+1)%n_corners]
    hc = offset_hole_from_corner(pt, (prev_pt, next_pt), hole_offset)
    hole_centers.append(hc)
    sk = sk.pushPoints([hc]).hole(hole_diameter)

# Step 5: Extrude
solid = sk.extrude(thickness)

# Step 6: Cut rectangular section from the top flat edge
# Rectangle is centered on the flat edge, aligned with flat edge, depth into part
rect_center_x = (flat_left_x + flat_right_x) / 2
rect_center_y = top_flat_height - rect_cut_depth/2
solid = solid.cut(
    cq.Workplane('XY')
    .center(rect_center_x, rect_center_y)
    .rect(rect_cut_width, rect_cut_depth)
    .extrude(thickness*2)
)

# Step 7: Cut cylindrical hole near base center
base_center = (0, 0)
base_hole_center = (0, base_hole_offset)
solid = solid.cut(
    cq.Workplane('XY')
    .center(*base_hole_center)
    .circle(base_hole_diameter/2)
    .extrude(thickness*2)
)

# Step 8: Final rotation and translation
if any(final_rotation):
    solid = solid.rotate((0,0,0), (1,0,0), final_rotation[0])
    solid = solid.rotate((0,0,0), (0,1,0), final_rotation[1])
    solid = solid.rotate((0,0,0), (0,0,1), final_rotation[2])
if any(final_translation):
    solid = solid.translate(final_translation)

# Export
solid.val().exportStl("Const.stl")