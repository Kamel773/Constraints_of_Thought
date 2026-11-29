import cadquery as cq
import math

# Parameters
sector_angle_deg = 30  # minor sector
sector_angle_rad = math.radians(sector_angle_deg)
r_outer = 0.18
r_inner = r_outer - 0.003  # marginally smaller
extrude_w = 0.0075
extrude_h = 0.750037
extrude_center_x = -0.00375
extrude_center_y = 0

# --- 1. Create sector profile (outer) on XZ plane ---
# We'll make a wire of a sector (arc + radii)
sector_pts = [
    (0, 0),
    (r_outer * math.cos(0), r_outer * math.sin(0)),
    (r_outer * math.cos(sector_angle_rad), r_outer * math.sin(sector_angle_rad)),
    (0, 0)
]

# CadQuery arc requires a center, start point, end point
# We'll build the sector using CQ's polyline and threePointArc
outer_sector = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(r_outer, 0)
    .threePointArc(
        (
            r_outer * math.cos(sector_angle_rad/2),
            r_outer * math.sin(sector_angle_rad/2)
        ),
        (
            r_outer * math.cos(sector_angle_rad),
            r_outer * math.sin(sector_angle_rad)
        )
    )
    .lineTo(0, 0)
    .close()
)

# --- 2. Extrude along rectangular path centered at (-0.00375, 0) (XY plane) ---
# Make path rectangle
path = (
    cq.Workplane("XY")
    .center(extrude_center_x, extrude_center_y)
    .rect(extrude_w, extrude_h, centered=True)
    .edges().toPending()
)
# Take wire for path
path_wire = path.val()

solid = outer_sector.sweep(path_wire, multisection=False)

# --- 3. Create inner sector for cut, same center, slightly smaller radius ---
inner_sector = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(r_inner, 0)
    .threePointArc(
        (
            r_inner * math.cos(sector_angle_rad/2),
            r_inner * math.sin(sector_angle_rad/2)
        ),
        (
            r_inner * math.cos(sector_angle_rad),
            r_inner * math.sin(sector_angle_rad)
        )
    )
    .lineTo(0, 0)
    .close()
)

# Sweep inner sector along same path for cut
inner_cut = inner_sector.sweep(path_wire, multisection=False)

# Cut inner from outer
hollow_sector = solid.cut(inner_cut)

# --- 4. Translate and rotate final object ---
final_part = (
    hollow_sector
    .translate((0.180047, -0.375015, 0))
    .rotate((0,0,0), (0,0,1), 180)
)

# Export STL
final_part.val().exportStl("CoT_RS.stl")
