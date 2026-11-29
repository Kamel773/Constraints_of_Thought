import cadquery as cq
import math

# ---------- PARAMETERS ----------
sector_radius_outer = 0.18
sector_angle_deg = 60  # Minor sector: <180 deg, e.g. 60°
sector_angle_rad = math.radians(sector_angle_deg)
sector_center = (0, 0, 0)

rect_path_width = 0.0075
rect_path_height = 0.750037
rect_path_center = (-0.00375, 0)

# Wall thickness (delta): make it small compared to radius
wall_thickness = 0.005  # e.g., 0.005 units
sector_radius_inner = sector_radius_outer - wall_thickness

# ---------- STEP 1: Outer Sector Profile (on XZ plane) ----------
def make_sector(radius, angle_deg, center=(0,0,0), plane_origin=(0,0,0), plane='XZ'):
    """Returns a CadQuery wire of a sector (arc + 2 lines) on the specified plane."""
    angle_rad = math.radians(angle_deg)
    # Start point (on arc): angle 0
    p0 = (radius * math.cos(0), radius * math.sin(0))
    # End point: angle = angle_rad
    p1 = (radius * math.cos(angle_rad), radius * math.sin(angle_rad))
    if plane == 'XZ':
        def to2d(p):
            return (p[0], p[1])
        def to3d(p):
            # Return as (x, z) for XZ, but CQ expects (x, y)
            return (p[0]+center[0], p[1]+center[2])
        workplane_str = 'XZ'
        origin = (plane_origin[0], plane_origin[2], plane_origin[1])  # XZ plane: (x, z, y)
    else:  # default: XY
        def to2d(p):
            return (p[0], p[1])
        def to3d(p):
            return (p[0]+center[0], p[1]+center[1])
        workplane_str = 'XY'
        origin = (plane_origin[0], plane_origin[1], plane_origin[2])
    # CQ expects (x, y) for 2D ops. For 'XZ', use (x, z) as (x, y) and use 'XZ' as plane.
    # Build sector as a 2D wire in that plane
    sector = (
        cq.Workplane(workplane_str, origin=origin)
        .moveTo(*to2d((0,0)))
        .lineTo(*to2d(p0))
        .radiusArc(to2d(p1), -radius)
        .lineTo(*to2d((0,0)))
        .close()
    )
    return sector

# Create outer sector profile
outer_sector = make_sector(sector_radius_outer, sector_angle_deg, center=sector_center, plane_origin=(0,0,0), plane='XZ')

# ---------- STEP 2: Rectangular Path (on XY plane, centered at (-0.00375, 0)) ----------
half_w = rect_path_width / 2
half_h = rect_path_height / 2
rect_center_x, rect_center_y = rect_path_center

# Rectangle path wire (in XY plane)
rect_path = (
    cq.Workplane('XY', origin=(rect_center_x, rect_center_y, 0))
    .rect(rect_path_width, rect_path_height, forConstruction=True)
    .edges()
)

# For sweep, make a wire object
# Must combine all four edges into a closed wire
edges = rect_path.objects
if len(edges) == 0:
    raise ValueError("No edges found for rectangle path!")
path_wire = cq.Wire.combine(tuple(edges))[0]

# ---------- STEP 3: Sweep the sector profile along the rectangular path ----------
solid_outer = outer_sector.sweep(path_wire, multisection=False, isFrenet=True)

# ---------- STEP 4: Inner (smaller) sector profile ----------
inner_sector = make_sector(sector_radius_inner, sector_angle_deg, center=sector_center, plane_origin=(0,0,0), plane='XZ')

# ---------- STEP 5: Negatively extrude inner sector along same path ----------
solid_inner = inner_sector.sweep(path_wire, multisection=False, isFrenet=True)

hollow_sector = solid_outer.cut(solid_inner)

# ---------- STEP 6: Translate the object ----------
hollow_sector = hollow_sector.translate((0.180047, -0.375015, 0))

# ---------- STEP 7: Rotate 180 deg around Z-axis ----------
hollow_sector = hollow_sector.rotate((0,0,0), (0,0,1), 180)

# ---------- EXPORT ----------
# Save as STL
hollow_sector.val().exportStl("Const.stl")