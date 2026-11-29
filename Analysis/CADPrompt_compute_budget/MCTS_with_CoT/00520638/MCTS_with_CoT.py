import cadquery as cq

# Base box dimensions
base_length = 1.10769
base_width = 0.474725
base_height = 0.18989

# Cylinder
cyl_diameter = base_length / 2  # 0.553845
cyl_radius = cyl_diameter / 2
cyl_height = base_width  # 0.474725

# Connector box
conn_box_w = cyl_diameter
conn_box_d = cyl_diameter
conn_box_h = cyl_height / 2  # 0.2373625

# Inner cylinder (cut)
inner_cyl_d = 0.194358
inner_cyl_r = inner_cyl_d / 2

# Polyline arm
polyline_pts = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (base_length/2, 0.613244),
    (base_length/2, 0.434708)
]

# Start with base box, centered at (0,0,0)
result = cq.Workplane("XY").box(base_length, base_width, base_height)

# Cylinder: position so it partially protrudes from base edge
# Place so cylinder center X is at (base_length/2 - cyl_radius) and Y=0
cyl_center_x = (base_length/2) - cyl_radius
cyl_center_y = 0
cyl_base_z = base_height/2 + cyl_height/2
cylinder = (
    cq.Workplane("XY")
    .center(cyl_center_x, cyl_center_y)
    .workplane(offset=base_height/2)
    .circle(cyl_radius)
    .extrude(cyl_height)
)
result = result.union(cylinder)

# Connector box: center on top of cylinder
conn_box_center_x = cyl_center_x
conn_box_center_y = 0
conn_box_center_z = base_height/2 + cyl_height + conn_box_h/2
connector_box = (
    cq.Workplane("XY")
    .center(conn_box_center_x, conn_box_center_y)
    .workplane(offset=base_height/2 + cyl_height)
    .box(conn_box_w, conn_box_d, conn_box_h, centered=(True, True, True))
)
result = result.union(connector_box)

# Subtract inner cylinder (cut)
# Same axis as main cylinder, passes through base, cylinder, and connector
inner_cyl_z = base_height/2 + cyl_height/2 + conn_box_h/2
inner_cyl_length = base_height + cyl_height + conn_box_h + 0.2
inner_cylinder = (
    cq.Workplane("XY")
    .center(cyl_center_x, 0)
    .workplane(offset=(base_height + cyl_height + conn_box_h)/2)
    .circle(inner_cyl_r)
    .extrude(inner_cyl_length, both=True)
)
result = result.cut(inner_cylinder)

# Subtract inner box (cut)
# Dimensions: width=inner_cyl_d, depth=inner_cyl_d, height=inner_cyl_length
# Centered at same as cylinder, aligned along the Z axis
inner_box = (
    cq.Workplane("XY")
    .center(cyl_center_x, 0)
    .workplane(offset=(base_height + cyl_height + conn_box_h)/2)
    .box(inner_cyl_d, inner_cyl_d, inner_cyl_length, centered=(True, True, True))
)
result = result.cut(inner_box)

# Add arm: polyline shape, extruded along width of the base
arm_wplane = cq.Workplane("XY").workplane(offset=base_height/2)
arm_profile = arm_wplane.polyline(polyline_pts).close()
# Extrude along Y, symmetric about Y=0
arm = arm_profile.extrude(base_width, both=True)
result = result.union(arm)

# Final orientation: rotate and translate if needed (not specified in detail)
# For this example, we leave as is

# Export
result.val().exportStl("MCTS_with_CoT.stl")