import cadquery as cq
import math

# PARAMETERS
sector_angle_deg = 30  # Minor sector angle in degrees
sector_angle_rad = math.radians(sector_angle_deg)
outer_radius = 0.18
inner_radius = outer_radius - 0.003  # Small difference for wall thickness

# Path rectangle parameters
rect_width = 0.0075
rect_length = 0.750037
rect_center_x = -0.00375
rect_center_y = 0.0

# 1. Create outer sector sketch on XZ plane (Y=0)
outer_sector = (
    cq.Workplane('XZ')
    .moveTo(0, 0)
    .radiusArc(
        (outer_radius * math.sin(sector_angle_rad),
         outer_radius * math.cos(sector_angle_rad)),
        outer_radius
    )
    .lineTo(0, outer_radius)
    .close()
)

# 2. Create path: rectangle on XY plane, centered at (-0.00375, 0)
path = (
    cq.Workplane('XY')
    .center(rect_center_x, rect_center_y)
    .rect(rect_width, rect_length, centered=True)
)

# 3. Sweep the sector along the rectangular path
solid = outer_sector.sweep(path, multisection=False)

# 4. Create inner (cut) sector on XZ plane
inner_sector = (
    cq.Workplane('XZ')
    .moveTo(0, 0)
    .radiusArc(
        (inner_radius * math.sin(sector_angle_rad),
         inner_radius * math.cos(sector_angle_rad)),
        inner_radius
    )
    .lineTo(0, inner_radius)
    .close()
)

# 5. Sweep the inner sector along the same path for cutting
cut_solid = inner_sector.sweep(path, multisection=False)

# 6. Subtract the inner sweep from the outer sweep to get a hollowed sector
result = solid.cut(cut_solid)

# 7. Translate and rotate the object
# Translate to (0.180047, -0.375015, 0) and rotate 180 deg around Z
final = (
    result
    .translate((0.180047, -0.375015, 0))
    .rotate((0, 0, 0), (0, 0, 1), 180)
)

# 8. Export to STL
final.val().exportStl("ToT.stl")