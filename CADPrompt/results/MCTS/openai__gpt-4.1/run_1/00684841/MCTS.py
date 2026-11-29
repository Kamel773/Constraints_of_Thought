import cadquery as cq
import math

# Parameters
theta = math.radians(30)  # Minor sector angle, 30 degrees for illustration
R_outer = 0.18
R_inner = 0.175  # Slightly smaller than 0.18

# Extrude path rectangle parameters
rect_width = 0.0075
rect_height = 0.750037
rect_center_x = -0.00375
rect_center_y = 0

# Helper: sector as a Face for sweeps, not just a wire
def sector_face(radius, angle_rad):
    wp = cq.Workplane("XZ")
    # Start at (radius, 0)
    wp = (
        wp.moveTo(radius, 0)
        .threePointArc(
            (radius * math.cos(angle_rad / 2), radius * math.sin(angle_rad / 2)),
            (radius * math.cos(angle_rad), radius * math.sin(angle_rad))
        )
        .lineTo(0, 0)
        .close()
    )
    # Now select the face, not the wire
    return wp

# 1. Outer sector: make as face for sweep
outer_sector = sector_face(R_outer, theta)

# 2. Extrude along path defined by rectangle on XY plane, centered at (-0.00375, 0)
# For sweep, path must be an Edge or Wire (not a Face)
# In this code, we use a line as sweep path; generally, swept along a line
# However, the original code intended a rectangle as a sweep 'path' - but sweep expects an Edge or Wire.
# In most cases, we want to sweep the sector along a straight line (e.g., z direction).

# Instead, let's create a line as the path
sweep_path = (
    cq.Workplane("XY")
    .moveTo(rect_center_x, rect_center_y - rect_height / 2)
    .lineTo(rect_center_x, rect_center_y + rect_height / 2)
    .val()
)

solid = outer_sector.sweep(sweep_path, multisection=False, isFrenet=True)

# 3. Inner sector (for hollow): face again
inner_sector = sector_face(R_inner, theta)
cutout = inner_sector.sweep(sweep_path, multisection=False, isFrenet=True)

hollowed = solid.cut(cutout)

# 4. Transform final object: translate, then rotate 180deg about Z
final_obj = (
    hollowed
    .translate((0.180047, -0.375015, 0))
    .rotate((0, 0, 0), (0, 0, 1), 180)
)

# Export as STL
final_obj.val().exportStl("MCTS.stl")