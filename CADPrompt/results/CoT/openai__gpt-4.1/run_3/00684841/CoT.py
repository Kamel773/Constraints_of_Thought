import cadquery as cq
import math

# Parameters
theta_deg = 30  # Minor sector angle in degrees
r_outer = 0.18
r_inner = 0.17  # Slightly smaller for the hollow sector
sector_center = (0, 0)

# Helper function to compute points
def polar_point(r, theta_deg):
    rad = math.radians(theta_deg)
    return (r * math.cos(rad), r * math.sin(rad))

# 1. Create outer sector sketch on XZ plane
outer_sector = (
    cq.Workplane('XZ')
    .sketch()
    .segment((0, 0), (r_outer, 0))
    .arc(center=(0, 0), radius=r_outer, start_angle=0, end_angle=theta_deg)
    .segment(polar_point(r_outer, theta_deg), (0, 0))
    .close()
    .finalize()
)

# 2. Create path for extrusion: rectangle on XY plane, centered at (-0.00375, 0)
# We'll create a path edge to sweep along (vertical edge on rectangle)
rect_wp = (
    cq.Workplane('XY')
    .center(-0.00375, 0)
    .rect(0.0075, 0.750037)
)
path_edge = rect_wp.edges('|Y').val()

# 3. Sweep the sector along the path
solid = outer_sector.sweep(path_edge)

# 4. Create inner sector (slightly smaller radius), on XZ, at same center
inner_sector = (
    cq.Workplane('XZ')
    .sketch()
    .segment((0, 0), (r_inner, 0))
    .arc(center=(0, 0), radius=r_inner, start_angle=0, end_angle=theta_deg)
    .segment(polar_point(r_inner, theta_deg), (0, 0))
    .close()
    .finalize()
)

# Sweep cutout along same path
cutout = inner_sector.sweep(path_edge)

# Subtract inner from outer
hollow_sector = solid.cut(cutout)

# 5. Transform: translate and rotate 180° about Z
final = hollow_sector.translate((0.180047, -0.375015, 0)).rotate((0, 0, 0), (0, 0, 1), 180)

# Export as STL
final.val().exportStl("CoT.stl")
