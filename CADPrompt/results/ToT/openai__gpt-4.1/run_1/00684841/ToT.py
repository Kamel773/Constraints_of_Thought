import cadquery as cq
import math

# Parameters
theta_deg = 30  # central angle of sector in degrees (adjust as needed for minor sector)
theta_rad = math.radians(theta_deg)
r_outer = 0.18
r_inner = 0.18 - 0.005  # marginally smaller

# Path rectangle parameters
rect_w = 0.0075
rect_h = 0.750037
rect_center_x = -0.00375
rect_center_y = 0

# --- Step 1: Create sector profile for outer wall ---
sector_pts = [
    (0, 0),
    (r_outer * math.cos(0), r_outer * math.sin(0))
]
# Arc points
arc_pts = []
for t in range(1, 11):
    angle = theta_rad * t / 10
    arc_pts.append((r_outer * math.cos(angle), r_outer * math.sin(angle)))
sector_pts += arc_pts
sector_pts.append((0, 0))  # Close the sector

outer_profile = (
    cq.Workplane("XZ")
    .polyline(sector_pts)
    .close()
)

# --- Step 2: Create the rectangle path ---
# Rectangle path is on XY, centered at (-0.00375, 0)
path = (
    cq.Workplane("XY")
    .center(rect_center_x, rect_center_y)
    .rect(rect_w, rect_h, forConstruction=False)
    .edges().toPending()
    .wire()
)

# Path sweep
solid = outer_profile.sweep(path, multisection=False)

# --- Step 3: Cut inner sector ---
sector_pts_inner = [
    (0, 0),
    (r_inner * math.cos(0), r_inner * math.sin(0))
]
arc_pts_inner = []
for t in range(1, 11):
    angle = theta_rad * t / 10
    arc_pts_inner.append((r_inner * math.cos(angle), r_inner * math.sin(angle)))
sector_pts_inner += arc_pts_inner
sector_pts_inner.append((0, 0))

inner_profile = (
    cq.Workplane("XZ")
    .polyline(sector_pts_inner)
    .close()
)

cut_solid = inner_profile.sweep(path, multisection=False)

# Cut out the inside
hollow_sector = solid.cut(cut_solid)

# --- Step 4: Transform the object ---
final_obj = (
    hollow_sector
    .translate((0.180047, -0.375015, 0))
    .rotate((0, 0, 0), (0, 0, 1), 180)
)

# --- Export ---
final_obj.val().exportStl("ToT.stl")