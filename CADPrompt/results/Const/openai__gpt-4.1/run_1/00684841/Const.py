import cadquery as cq
import math

# Parameters
sector_radius = 0.18
sector_angle_deg = 60  # <90°, e.g. 60° sector
sector_angle_rad = math.radians(sector_angle_deg)
sector_inner_eps = 0.001
sector_inner_radius = sector_radius - sector_inner_eps

# Rectangle path parameters
rect_width = 0.0075
rect_height = 0.750037
rect_center_x = -0.00375
rect_center_y = 0

# Step 1: Create sector profile on XZ plane (radius 0.18, angle 60°)
def make_sector(radius, angle_rad):
    # Returns a CQ wire (closed) representing a minor sector centered at (0,0) on current plane
    pts = []
    # Arc from 0 to angle
    arc_pts = [
        (radius*math.cos(t), radius*math.sin(t))
        for t in [0, angle_rad]
    ]
    # Chord endpoints
    start_pt = arc_pts[0]
    end_pt = arc_pts[1]
    # Sector: arc + chord + line back to start
    return (
        cq.Workplane("XZ")
        .moveTo(0, 0)
        .lineTo(*start_pt)
        .threePointArc(end_pt, (radius*math.cos(angle_rad/2), radius*math.sin(angle_rad/2)))
        .lineTo(0, 0)
        .close()
    )

# For more accurate arc, use .radiusArc
# But better: build with polar array of points for arc

def make_sector_profile(wp, radius, angle_rad, num_pts=32):
    # wp: starting Workplane
    arc_pts = [
        (radius*math.cos(t), radius*math.sin(t))
        for t in [i*angle_rad/num_pts for i in range(num_pts+1)]
    ]
    profile = wp.moveTo(0, 0).lineTo(*arc_pts[0])
    for pt in arc_pts[1:]:
        profile = profile.lineTo(*pt)
    profile = profile.lineTo(0, 0).close()
    return profile

# Step 2: Create rectangle path on XY plane, centered at (-0.00375, 0)
path = (
    cq.Workplane("XY")
    .center(rect_center_x, rect_center_y)
    .rect(rect_width, rect_height, forConstruction=True)
    .edges().toPending()
)
# The rectangle creates 4 edges; we'll use one edge as the path, but we want a closed loop path, so we'll use a wire
rect_wire = (
    cq.Workplane("XY")
    .center(rect_center_x, rect_center_y)
    .rect(rect_width, rect_height)
    .wire()
    .val()
)

# Step 3: Sweep sector along rectangle wire to form solid
sector_profile = make_sector_profile(cq.Workplane("XZ"), sector_radius, sector_angle_rad)
solid = sector_profile.sweep(rect_wire)

# Step 4: Smaller sector for hollow part
sector_profile_inner = make_sector_profile(cq.Workplane("XZ"), sector_inner_radius, sector_angle_rad)

# Step 5: Hollow out by sweeping inner sector and subtracting
solid_inner = sector_profile_inner.sweep(rect_wire)
hollow = solid.cut(solid_inner)

# Step 6: Translate to (0.180047, -0.375015, 0)
hollow = hollow.translate((0.180047, -0.375015, 0))

# Step 7: Rotate 180° around Z axis
hollow = hollow.rotate((0,0,0), (0,0,1), 180)

# Export as STL
hollow.val().exportStl("Const.stl")