import cadquery as cq
import math

# Dimensions
d_length = 1.10769
d_width = 0.474725
d_height = 0.18989

# Cylinder (on top of base)
cyl_diam = d_length / 2
cyl_radius = cyl_diam / 2
cyl_height = d_width

# Connector box (on top of cylinder)
conn_len = cyl_diam
conn_width = cyl_diam
conn_height = cyl_height / 2

# Inner cylinder (cut)
inner_cyl_diam = 0.194358
inner_cyl_radius = inner_cyl_diam / 2

# Inner box (cut)
inner_box_len = inner_cyl_diam
inner_box_width = inner_cyl_diam
inner_box_height = conn_height + cyl_height + d_height + 0.01

# Arm polyline points (XY)
arm_poly_pts = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (d_length/2, 0.613244),
    (d_length/2, 0.434708)
]
arm_depth = d_width

# 1. Base box
result = cq.Workplane("XY").box(d_length, d_width, d_height, centered=(True, True, False))

# 2. Add cylinder (partially protruding from base box)
cyl_x = (d_length/2) - (cyl_radius * 0.4)
cyl_z = d_height
result = result.union(
    cq.Workplane("XY")
    .center(cyl_x, 0)
    .transformed(offset=(0, 0, cyl_z))
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# 3. Connector box on top of cylinder (centered)
conn_z = d_height + cyl_height
result = result.union(
    cq.Workplane("XY")
    .center(cyl_x, 0)
    .transformed(offset=(0, 0, conn_z))
    .box(conn_len, conn_width, conn_height, centered=(True, True, False))
)

# 4. Subtract inner cylinder (hole through cylinder and connector)
cut_cyl_z = d_height
cut_cyl_height = cyl_height + conn_height + 2*d_height
result = result.cut(
    cq.Workplane("XY")
    .center(cyl_x, 0)
    .transformed(offset=(0, 0, cut_cyl_z - 0.01))
    .circle(inner_cyl_radius)
    .extrude(cut_cyl_height)
)

# 5. Subtract inner box (through center of cylinder and connector)
cut_box_z = d_height
result = result.cut(
    cq.Workplane("XY")
    .center(cyl_x, 0)
    .transformed(offset=(0, 0, cut_box_z - 0.01))
    .box(inner_box_len, inner_box_width, inner_box_height, centered=(True, True, False))
)

# 6. Add arm (polyline, extruded along width)
arm_offset_x = -d_length/2
arm_pts = [(x + arm_offset_x, y) for (x, y) in arm_poly_pts]
result = result.union(
    cq.Workplane("XY")
    .polyline(arm_pts)
    .close()
    .extrude(arm_depth)
)

# 7. Final orientation (nothing extra needed; bottom at Z=0)

result.val().exportStl("MCTS_with_Const.stl")
