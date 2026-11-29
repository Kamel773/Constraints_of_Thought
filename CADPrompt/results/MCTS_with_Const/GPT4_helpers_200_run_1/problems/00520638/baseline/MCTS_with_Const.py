import cadquery as cq
import math

# Dimensions
length = 1.10769
width = 0.474725
height = 0.18989

# Cylinder dimensions
cyl_diam = length / 2  # ~0.553845
cyl_height = width    # 0.474725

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

# 1. Create base box
result = cq.Workplane("XY").box(length, width, height)

# 2. Add cylinder, partially protruding from the base box
# Cylinder is placed so its base sits on top of the base box,
# and it is offset so that it partially protrudes from the side of the base box
# Let's make it protrude by 1/4 of its diameter from one end
cyl_offset_x = (length/2) - (cyl_diam/2) + (cyl_diam/4)
cyl_center_y = 0
cyl_base_z = height/2 + cyl_height/2
result = result.union(
    cq.Workplane("XY")
      .center(cyl_offset_x, cyl_center_y)
      .workplane(offset=height/2 + cyl_height/2)
      .cylinder(cyl_height, cyl_diam/2)
)

# 3. Add connector box, centered on top of the cylinder
conn_box_center_x = cyl_offset_x
conn_box_center_y = 0
conn_box_base_z = height/2 + cyl_height + conn_box_height/2
result = result.union(
    cq.Workplane("XY")
      .center(conn_box_center_x, conn_box_center_y)
      .workplane(offset=height/2 + cyl_height + conn_box_height/2)
      .box(conn_box_size, conn_box_size, conn_box_height)
)

# 4. Subtract inner cylinder (through cylinder and connector box)
# Place at center of cylinder
inner_cyl_height = cyl_height + conn_box_height + 2*height  # ensure it cuts through all
result = result.cut(
    cq.Workplane("XY")
      .center(cyl_offset_x, cyl_center_y)
      .workplane(offset=height/2 + cyl_height/2)
      .cylinder(inner_cyl_height, inner_cyl_diam/2)
)

# 5. Subtract inner box (through center of cylinder and connector)
inner_box_height = inner_cyl_height
result = result.cut(
    cq.Workplane("XY")
      .center(cyl_offset_x, cyl_center_y)
      .workplane(offset=height/2 + cyl_height/2)
      .box(inner_box_size, inner_box_size, inner_box_height, centered=(True, True, True))
)

# 6. Add arm: polyline extruded along width
# Arm polyline is defined in XY, extrude along Z (width)
# Place at base level (z = -height/2)
# To rotate and place arm appropriately, we will align it with the side of the base
arm_profile = cq.Workplane("XY").polyline(arm_pts).close()
arm_solid = (
    arm_profile
    .workplane(offset=-height/2)
    .extrude(width)
)
result = result.union(arm_solid)

# 7. Rotate and translate assembly as required (no explicit orientation was specified, so we keep default)
# If further alignment is required, apply here (currently identity)

# Export
result.val().exportStl("MCTS_with_Const.stl")
