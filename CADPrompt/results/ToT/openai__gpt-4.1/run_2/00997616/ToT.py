import cadquery as cq

# Parameters
total_width = 1.30586
rect_height = 0.616516
total_height = 1.25576
extrude_thickness = 0.023051
corner_tri_base = 0.019678
corner_tri_height = 0.101205

# Key points
y0 = 0
# Rectangle base: centered at x = total_width/2
y1 = rect_height
# Triangle apex
y2 = total_height

# Rectangle corners (before corner cut)
p_bl = (0, y0)  # bottom left
p_br = (total_width, y0)  # bottom right
p_tr = (total_width, y1)  # top right
p_tl = (0, y1)  # top left

# Isosceles triangle apex
p_apex = (total_width/2, y2)

# Cut triangle at bottom left (from p_bl along +x and +y)
p_bl_cut1 = (p_bl[0] + corner_tri_base, p_bl[1])
p_bl_cut2 = (p_bl[0], p_bl[1] + corner_tri_height)

# Cut triangle at bottom right (from p_br along -x and +y)
p_br_cut1 = (p_br[0] - corner_tri_base, p_br[1])
p_br_cut2 = (p_br[0], p_br[1] + corner_tri_height)

# Build the profile polygon, starting at bottom left cut point, going CCW
profile_pts = [
    p_bl_cut2,        # bottom left, up
    p_bl_cut1,        # bottom left, right
    p_br_cut1,        # bottom right, left
    p_br_cut2,        # bottom right, up
    p_tr,             # rectangle top right
    p_apex,           # triangle apex
    p_tl,             # rectangle top left
]

result = (
    cq.Workplane("XY")
    .polyline(profile_pts)
    .close()
    .extrude(extrude_thickness)
)

# Center of bounding rectangle for translation
center_x = total_width / 2
center_y = total_height / 2

# Target center position
target_center = (0.605354, -0.75, 0)

# Compute translation vector: (target - current)
dx = target_center[0] - center_x
dy = target_center[1] - center_y
dz = target_center[2]

# Rotate -90 deg around Z and translate
result = (
    result.rotate((0, 0, 0), (0, 0, 1), -90)
          .translate((dx, dy, dz))
)

# Export STL
result.val().exportStl("ToT.stl")