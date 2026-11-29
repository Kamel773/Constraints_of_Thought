import cadquery as cq
import math

# Parameters
outer_radius = 0.18
inner_radius = 0.178  # Marginally smaller for hollowing
sector_angle_deg = 40
sector_angle_rad = math.radians(sector_angle_deg)
extrude_rect_width = 0.0075
extrude_rect_height = 0.750037
extrude_rect_center_x = -0.00375
extrude_rect_center_y = 0
num_arc_pts = 64  # More points for smoother sector

# Helper to make sector profile on XZ plane
def make_sector_profile(radius):
    pts = [(0, 0)]
    for i in range(num_arc_pts + 1):
        angle = i * sector_angle_rad / num_arc_pts
        x = radius * math.cos(angle)
        z = radius * math.sin(angle)
        pts.append((x, z))
    pts.append((0, 0))
    return cq.Workplane("XZ").polyline(pts).close()

# Outer sector profile
sector_profile = make_sector_profile(outer_radius)

# Create the path: a rectangle wire centered at (-0.00375, 0) on XY plane
# Rectangle from (-w/2, -h/2) to (w/2, h/2) centered at (cx, cy)
rect_pts = [
    (extrude_rect_center_x - extrude_rect_width/2, extrude_rect_center_y - extrude_rect_height/2),
    (extrude_rect_center_x + extrude_rect_width/2, extrude_rect_center_y - extrude_rect_height/2),
    (extrude_rect_center_x + extrude_rect_width/2, extrude_rect_center_y + extrude_rect_height/2),
    (extrude_rect_center_x - extrude_rect_width/2, extrude_rect_center_y + extrude_rect_height/2),
    (extrude_rect_center_x - extrude_rect_width/2, extrude_rect_center_y - extrude_rect_height/2),
]
rect_path = cq.Workplane("XY").polyline(rect_pts).close().wire().val()

# Sweep the sector profile along the rectangle path
solid = sector_profile.sweep(rect_path, multisection=False)

# Inner sector profile for the cut (hollow)
inner_sector_profile = make_sector_profile(inner_radius)

# Sweep inner sector along the same rectangle path
cut_solid = inner_sector_profile.sweep(rect_path, multisection=False)

# Subtract inner from outer to get hollow sector of cylinder
result = solid.cut(cut_solid)

# Final position: translate then rotate 180 deg around Z at origin
result = result.translate((0.180047, -0.375015, 0)).rotate((0, 0, 0), (0, 0, 1), 180)

# Export
result.val().exportStl("MCTS_with_Const.stl")
