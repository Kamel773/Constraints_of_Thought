import cadquery as cq

# Base box dimensions
base_length = 1.10769
base_width = 0.474725
base_height = 0.18989

# Cylinder dimensions
cyl_diameter = base_length / 2  # 0.553845
cyl_height = base_width  # 0.474725
cyl_radius = cyl_diameter / 2

# Cylinder position: partially protruding from one side (let's have its center at the edge of the base)
cyl_center_x = (base_length / 2)  # Place at one end
cyl_center_y = 0
cyl_center_z = base_height + cyl_height / 2

# Connector box dimensions
conn_box_size = cyl_diameter  # width and length
conn_box_height = cyl_height / 2  # 0.2373625
conn_box_center_z = base_height + cyl_height + conn_box_height / 2

# Inner cylinder for subtraction
inner_cyl_diameter = 0.194358
inner_cyl_radius = inner_cyl_diameter / 2
inner_cyl_height = conn_box_height + cyl_height + base_height + 1  # Cut through all
inner_cyl_center_x = cyl_center_x
inner_cyl_center_y = cyl_center_y
inner_cyl_center_z = base_height + cyl_height / 2 + conn_box_height / 2

# Inner box for subtraction
inner_box_size = inner_cyl_diameter
inner_box_height = inner_cyl_height
inner_box_center_x = cyl_center_x
inner_box_center_y = cyl_center_y
inner_box_center_z = inner_cyl_center_z

# Arm polyline points, use base_length for variable
arm_pts = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (base_length / 2, 0.613244),
    (base_length / 2, 0.434708)
]
arm_extrude = base_width
arm_center_y = 0  # Centered on Y
arm_z = base_height / 2  # Place at mid-height of base

# Start modeling
# 1. Base
result = cq.Workplane("XY").box(base_length, base_width, base_height)

# 2. Cylinder (partially protruding from one side along X, centered along Y)
result = result.union(
    cq.Workplane("XY")
    .center(cyl_center_x - base_length / 2, 0)
    .workplane(offset=base_height)
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# 3. Connector box on top of cylinder
result = result.union(
    cq.Workplane("XY")
    .center(cyl_center_x - base_length / 2, 0)
    .workplane(offset=base_height + cyl_height)
    .box(conn_box_size, conn_box_size, conn_box_height, centered=(True, True, False))
)

# 4. Subtract inner cylinder (cut through cylinder and connector)
result = result.cut(
    cq.Workplane("XY")
    .center(cyl_center_x - base_length / 2, 0)
    .workplane(offset=0)
    .circle(inner_cyl_radius)
    .extrude(inner_cyl_height, both=True)
)

# 5. Subtract inner box (aligned with inner cylinder)
result = result.cut(
    cq.Workplane("XY")
    .center(cyl_center_x - base_length / 2, 0)
    .workplane(offset=0)
    .box(inner_box_size, inner_box_size, inner_box_height, centered=(True, True, True))
)

# 6. Add the arm as a polyline, extruded along base width
# Place arm at X=0 in the base's frame, Y=0 (centered), Z=top of base
arm_wplane = cq.Workplane("XY").workplane(offset=base_height)
arm_profile = arm_wplane.moveTo(arm_pts[0][0] - base_length / 2, arm_pts[0][1] - base_width / 2)
for pt in arm_pts[1:]:
    arm_profile = arm_profile.lineTo(pt[0] - base_length / 2, pt[1] - base_width / 2)
arm_profile = arm_profile.close()
arm_solid = arm_profile.extrude(arm_extrude)
result = result.union(arm_solid)

# 7. Final rotation and translation if needed (align assembly as required)
# (No explicit transformation described, so keep original orientation)

result.val().exportStl("MCTS_with_CoT.stl")