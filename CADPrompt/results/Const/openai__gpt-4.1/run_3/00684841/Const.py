import cadquery as cq
import math

# PARAMETERS
outer_radius = 0.18               # Outer radius of sector
sector_angle_deg = 60             # Minor sector angle in degrees (you may adjust <180)
sector_angle_rad = math.radians(sector_angle_deg)
delta = 0.005                     # Wall thickness (must be much less than outer_radius)
inner_radius = outer_radius - delta

# Extrusion path (rectangle)
path_width = 0.0075
path_height = 0.750037
path_center_x = -0.00375
path_center_y = 0

# --- Step 1: Sketch outer sector on XZ plane ---
# We'll use a construction plane on XZ at origin
# Draw sector counterclockwise from 0 to sector_angle_deg
outer_sector = (
    cq.Workplane("XZ")
    .moveTo(outer_radius, 0)
    .threePointArc(
        (
            outer_radius * math.cos(sector_angle_rad / 2),
            outer_radius * math.sin(sector_angle_rad / 2),
        ),
        (outer_radius * math.cos(sector_angle_rad), outer_radius * math.sin(sector_angle_rad)),
    )
    .lineTo(0, 0)
    .close()
)

# --- Step 2: Define extrusion path (rectangle in XY plane at Z=0) ---
# Rectangle centered at (path_center_x, path_center_y, 0)
path = (
    cq.Workplane("XY")
    .center(path_center_x, path_center_y)
    .rect(path_width, path_height, centered=True)
)

# Convert path to wire for sweep (the rectangle)
path_wire = path.wires().val()

# --- Step 3: Sweep outer sector along path ---
outer_solid = outer_sector.sweep(path_wire, multisection=False, isFrenet=True)

# --- Step 4: Sketch inner sector (same center, smaller radius, same angle) ---
inner_sector = (
    cq.Workplane("XZ")
    .moveTo(inner_radius, 0)
    .threePointArc(
        (
            inner_radius * math.cos(sector_angle_rad / 2),
            inner_radius * math.sin(sector_angle_rad / 2),
        ),
        (inner_radius * math.cos(sector_angle_rad), inner_radius * math.sin(sector_angle_rad)),
    )
    .lineTo(0, 0)
    .close()
)

# --- Step 5: Sweep inner sector along same path ---
inner_solid = inner_sector.sweep(path_wire, multisection=False, isFrenet=True)

# --- Step 6: Subtract inner from outer to make hollow shell ---
hollow_sector = outer_solid.cut(inner_solid)

# --- Step 7: Translate object to desired position ---
hollow_sector = hollow_sector.translate((0.180047, -0.375015, 0))

# --- Step 8: Rotate 180 degrees around Z axis ---
hollow_sector = hollow_sector.rotate((0, 0, 0), (0, 0, 1), 180)

# Export as STL
hollow_sector.val().exportStl("Const.stl")