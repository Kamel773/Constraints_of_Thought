import cadquery as cq
import math

# Parameters
o_radius = 0.18  # Outer radius
sector_angle = math.radians(20)  # Minor sector (20 degrees)
inner_offset = 0.0005  # Inner sector slightly smaller
inner_radius = o_radius - inner_offset

# Path rectangle parameters
rect_w = 0.0075
rect_h = 0.750037
rect_cx = -0.00375  # Rectangle centered at (-0.00375, 0) on XY
rect_cy = 0

# 1. Create the minor sector sketch on the XZ plane
def make_sector(radius, angle=sector_angle, segments=32):
    pts = [(0, 0)]
    for i in range(segments+1):
        theta = i * angle / segments
        x = radius * math.cos(theta)
        y = radius * math.sin(theta)
        pts.append((x, y))
    pts.append((0, 0))
    return pts

sector_pts = make_sector(o_radius)

# Make sector on XZ (so (x, z) instead of (x, y)), then workplane is XZ
sector_wire = (
    cq.Workplane("XZ")
    .polyline(sector_pts)
    .close()
)

# 2. Make rectangle path on XY, centered at (-0.00375, 0)
rect_path = (
    cq.Workplane("XY")
    .center(rect_cx, rect_cy)
    .rect(rect_w, rect_h)
    .edges()  # select edges of the rectangle
    .vals()
)
# For sweep, pick one edge (long edge)
# We'll use the edge running along the y-axis (vertical)
# Find the edge whose length is close to rect_h
path_edge = [e for e in rect_path if abs(e.Length() - rect_h) < 1e-5][0]

# 3. Sweep the sector along the rectangle edge
swept = sector_wire.sweep(path_edge)

# 4. Create the inner sector sketch (slightly smaller radius)
inner_sector_pts = make_sector(inner_radius)
inner_sector_wire = (
    cq.Workplane("XZ")
    .polyline(inner_sector_pts)
    .close()
)

# 5. Sweep the inner sector along the same rectangle edge
inner_swept = inner_sector_wire.sweep(path_edge)

# 6. Cut inner_swept from swept
hollow_sector = swept.cut(inner_swept)

# 7. Transform: translate to (0.180047, -0.375015, 0), then rotate 180 deg about Z
final_obj = (
    hollow_sector
    .translate((0.180047, -0.375015, 0))
    .rotate((0,0,0), (0,0,1), 180)
)

# Export to STL
final_obj.val().exportStl("ToT.stl")