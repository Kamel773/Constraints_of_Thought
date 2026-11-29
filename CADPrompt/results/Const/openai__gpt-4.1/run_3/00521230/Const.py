import cadquery as cq
import math

# Parameters
d_cyl = 0.02262      # Cylinder diameter
h_cyl = 0.75         # Cylinder height
d_hole = 0.015476    # Hole diameter

# Offsets from edges for hole centers (from respective faces along cylinder axis)
hole1_offset = 0.004167    # From top face
top_hole_pos = h_cyl/2 - hole1_offset

hole2_offset = 0.123228    # From bottom face
bottom_hole2_pos = -h_cyl/2 + hole2_offset

hole3_offset = 0.06399     # From bottom face
bottom_hole3_pos = -h_cyl/2 + hole3_offset

# Hole radial positions (all on outer surface)
hole_radius = d_cyl/2 - 1e-5  # Slightly inside the cylinder so the hole is fully within material

# Angles for holes (degrees)
hole_angles = [0, 120, 240]  # Around Z (cylinder) axis

# Z positions for hole centers
hole_zs = [top_hole_pos, bottom_hole2_pos, bottom_hole3_pos]

# Main cylinder
cyl = cq.Workplane("XY").circle(d_cyl/2).extrude(h_cyl)

# Create all three holes as through-slots
result = cyl
for i in range(3):
    angle_deg = hole_angles[i]
    angle_rad = math.radians(angle_deg)
    z_pos = hole_zs[i]
    # Compute position of hole center in XY plane (on cylinder surface, at given angle)
    x = hole_radius * math.cos(angle_rad)
    y = hole_radius * math.sin(angle_rad)
    # Each hole: sketch on a plane normal to cylinder axis at the point (x, y, z_pos)
    # To do this, use Workplane 'plane' method to set origin and normal for hole direction
    # The holes are perpendicular to the cylinder axis (radial holes)
    # So, normal vector is from (0,0) outward to (x,y,0) => (x, y, 0)
    # But normalize vector
    dx = x
    dy = y
    dz = 0
    norm = math.sqrt(dx*dx + dy*dy)
    nx = dx/norm
    ny = dy/norm
    nz = 0
    # Plane for the hole
    hole_plane = cq.Workplane(cq.Plane(origin=(x, y, z_pos), xDir=(0,0,1), normal=(nx, ny, nz)))
    # Make through-hole by cutting a cylinder oriented along the radial vector
    # The length is more than enough to cut fully through
    result = result.cut(
        hole_plane.circle(d_hole/2).extrude(d_cyl*1.2, both=True)
    )

# Rotate cylinder from Z axis to X axis (about Y axis by 90 deg)
result = result.rotate((0,0,0), (0,1,0), 90)

# Optionally, translate for desired orientation (here, origin at (0,0,0))
# result = result.translate((0,0,0))

# Export
result.val().exportStl("Const.stl")