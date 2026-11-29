import cadquery as cq
import math

# Dimensions
length = 1.10769
width = 0.474725
height = 0.18989

# Cylinder dimensions
cyl_diam = length / 2  # 0.553845
cyl_height = width     # 0.474725

# Connector box dimensions
conn_box_size = cyl_diam  # Square cross-section
conn_box_height = cyl_height / 2  # 0.2373625

# Inner cylinder (for subtraction)
inner_cyl_diam = 0.194358

# Inner box (for subtraction)
inner_box_size = inner_cyl_diam  # Square cross-section

# Arm polyline points (XY)
arm_pts = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (length/2, 0.613244),
    (length/2, 0.434708)
]

# 1. Create base box, centered at (0,0,0)
base = cq.Workplane("XY").box(length, width, height)

# 2. Add cylinder, partially protruding from the base box
# Cylinder sits so its base is flush with the top of the base
# Protrudes 1/4 of its diameter beyond the positive X edge
# The left side of the cylinder (minX) is at (length/2 - cyl_diam/2) and the right side at (length/2 + cyl_diam/2)
# Protrude by 1/4 diameter beyond +X, so center at:
cyl_protrusion = cyl_diam / 4  # How much to protrude beyond base
cyl_center_x = (length / 2) - (cyl_diam / 2) + cyl_protrusion
cyl_center_y = 0
cyl_base_z = height / 2  # Cylinder sits on top of base
cylinder = (
    cq.Workplane("XY")
    .center(cyl_center_x, cyl_center_y)
    .workplane(offset=cyl_base_z)
    .cylinder(cyl_height, cyl_diam / 2)
)

# 3. Add connector box, centered on top of the cylinder
conn_box_center_x = cyl_center_x
conn_box_center_y = 0
conn_box_base_z = cyl_base_z + cyl_height / 2 + conn_box_height / 2
connector_box = (
    cq.Workplane("XY")
    .center(conn_box_center_x, conn_box_center_y)
    .workplane(offset=conn_box_base_z)
    .box(conn_box_size, conn_box_size, conn_box_height, centered=(True, True, True))
)

# 4. Subtract inner cylinder (through cylinder and connector box)
# Place at center of cylinder, tall enough to go through base, cylinder, and connector
inner_cyl_height = height + cyl_height + conn_box_height + 2 * 0.05  # extra 0.05 for safety
inner_cyl_z = cyl_base_z + (cyl_height + conn_box_height) / 2 - inner_cyl_height / 2 + 0.05  # so it goes from below base up through connector
inner_cyl = (
    cq.Workplane("XY")
    .center(cyl_center_x, cyl_center_y)
    .workplane(offset=inner_cyl_z)
    .cylinder(inner_cyl_height, inner_cyl_diam / 2)
)

# 5. Subtract inner box (through center of cylinder and connector)
inner_box_height = inner_cyl_height
inner_box_z = inner_cyl_z
inner_box = (
    cq.Workplane("XY")
    .center(cyl_center_x, cyl_center_y)
    .workplane(offset=inner_box_z)
    .box(inner_box_size, inner_box_size, inner_box_height, centered=(True, True, True))
)

# 6. Add arm: polyline extruded along width
# Arm is at base level (Z = -height/2), extruded along Y (+/- width/2)
# We'll create the arm profile in the XY plane and extrude symmetrically about Y=0
arm_profile = (
    cq.Workplane("XY")
    .polyline(arm_pts)
    .close()
)
# Place arm at Z = -height/2 (base's bottom), extrude symmetrically about Y=0
arm_solid = (
    arm_profile
    .workplane(offset=-height/2)
    .extrude(width, both=True)
)

# 7. Union all features, then subtract cutouts, ensuring a single solid
result = base.union(cylinder).union(connector_box).union(arm_solid)
result = result.cut(inner_cyl).cut(inner_box)

# 8. (No further rotation/translation specified)

# Export
result.val().exportStl("MCTS_with_Const.stl")
