import cadquery as cq
import math
# Parameters
base_length = 1.10769
base_width = 0.474725
base_height = 0.18989
cyl_diam = base_length / 2
cyl_height = base_width
conn_size = cyl_diam
conn_height = cyl_height / 2
inner_cyl_diam = 0.194358
inner_box_size = inner_cyl_diam
# 1. Create base box
base = cq.Workplane('XY').box(base_length, base_width, base_height)
# 2. Add cylinder, partially protruding from base (let's make it protrude half its diameter past one end)
cyl_center_x = base_length/2 - cyl_diam/2  # So half the cylinder extends past +X edge
cyl_center_y = 0
cyl_center_z = base_height/2 + cyl_height/2
cyl = (
    cq.Workplane('XY')
    .center(cyl_center_x, cyl_center_y)
    .workplane(offset=base_height/2)
    .circle(cyl_diam/2)
    .extrude(cyl_height)
)
result = base.union(cyl)
# 3. Add connector box, centered on top of cylinder
conn_center_x = cyl_center_x
conn_center_y = 0
conn_center_z = base_height + cyl_height + conn_height/2 - cyl_height/2  # On top of cylinder
conn_box = (
    cq.Workplane('XY')
    .center(conn_center_x, conn_center_y)
    .workplane(offset=base_height + cyl_height)
    .box(conn_size, conn_size, conn_height, centered=(True, True, True))
)
result = result.union(conn_box)
# 4. Subtract inner cylinder (through the center of cylinder & connector)
inner_cyl_center_x = cyl_center_x
inner_cyl_center_y = 0
inner_cyl_center_z = base_height/2 + cyl_height/2  # goes through base and cylinder
inner_cyl_length = base_height + cyl_height + conn_height  # Full stack
inner_cyl = (
    cq.Workplane('XY')
    .center(inner_cyl_center_x, inner_cyl_center_y)
    .workplane(offset=base_height/2)
    .circle(inner_cyl_diam/2)
    .extrude(inner_cyl_length, both=True)
)
result = result.cut(inner_cyl)
# 5. Subtract inner box (same size as inner cylinder diameter, cut through center of cylinder & connector)
inner_box_center_x = cyl_center_x
inner_box_center_y = 0
inner_box_center_z = base_height/2 + cyl_height/2
inner_box_depth = base_height + cyl_height + conn_height
inner_box = (
    cq.Workplane('XY')
    .center(inner_box_center_x, inner_box_center_y)
    .workplane(offset=base_height/2)
    .box(inner_box_size, inner_box_size, inner_box_depth, centered=(True, True, True))
)
result = result.cut(inner_box)
# 6. Add arm extruded along base width, polyline in XY, extruded along Z
# Arm polyline points
length = base_length
arm_pts = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (length/2, 0.613244),
    (length/2, 0.434708)
]
# Move arm to start at correct Z (on base top) and Y (aligned with base)
arm_offset_x = -base_length/2
arm_offset_y = -base_width/2
arm_profile = (cq.Workplane('XY')
               .polyline([(x+arm_offset_x, y+arm_offset_y) for (x, y) in arm_pts])
               .close())
arm = (
    arm_profile
    .workplane(offset=base_height)
    .extrude(base_width, both=False)
)
result = result.union(arm)
# 7. Final orientation and translation (if required, e.g., align to world origin base bottom at Z=0)
# (Already aligned; if not, could move here)
# Export
result.val().exportStl("MCTS_with_CoT.stl")