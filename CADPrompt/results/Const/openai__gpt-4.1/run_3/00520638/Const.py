import cadquery as cq

# Step 1: Base box
length = 1.10769
width = 0.474725
height = 0.18989
base = cq.Workplane('XY').box(length, width, height)

# Step 2: Cylinder (on top of base)
cyl_diameter = length / 2  # 0.553845
cyl_height = width         # 0.474725

# Step 3: Position cylinder so it is centered in Y, sits atop the base, and protrudes along X
# Cylinder is placed so its center_x = base_x_min + cyl_diameter/2
base_x_min = -length / 2
cyl_center_x = base_x_min + cyl_diameter / 2
cyl_center_y = 0
cyl_base_z = height / 2   # sits atop the base
cylinder = (
    cq.Workplane('XY')
      .center(cyl_center_x, cyl_center_y)
      .workplane(offset=cyl_base_z)
      .circle(cyl_diameter / 2)
      .extrude(cyl_height)
)

# Step 4: Connector box (square cross-section, on top of cylinder)
conn_length = cyl_diameter
conn_width = cyl_diameter
conn_height = cyl_height / 2

# Step 5: Align connector centrally on top of cylinder
conn_center_x = cyl_center_x
conn_center_y = cyl_center_y
conn_base_z = cyl_base_z + cyl_height
connector = (
    cq.Workplane('XY')
      .center(conn_center_x, conn_center_y)
      .workplane(offset=conn_base_z)
      .box(conn_length, conn_width, conn_height, centered=(True, True, False))
)

# Union base, cylinder, connector
assembly = base.union(cylinder).union(connector)

# Step 6: Subtract inner cylinder (vertical, through cylinder and connector)
inner_cyl_diameter = 0.194358
inner_cyl_height = conn_height + cyl_height + 2*height  # Extend enough to cut through all
inner_cyl_base_z = cyl_base_z  # Start at bottom of cylinder
inner_cylinder = (
    cq.Workplane('XY')
      .center(cyl_center_x, cyl_center_y)
      .workplane(offset=cyl_base_z)
      .circle(inner_cyl_diameter / 2)
      .extrude(inner_cyl_height)
)
assembly = assembly.cut(inner_cylinder)

# Step 7: Subtract inner box (cube, centered, cuts through cylinder and connector)
inner_box_length = inner_cyl_diameter
inner_box_width = inner_cyl_diameter
inner_box_height = conn_height + cyl_height + 2*height  # Extend enough to cut through all
inner_box_base_z = cyl_base_z  # Start at bottom of cylinder
inner_box = (
    cq.Workplane('XY')
      .center(cyl_center_x, cyl_center_y)
      .workplane(offset=cyl_base_z)
      .box(inner_box_length, inner_box_width, inner_box_height, centered=(True, True, False))
)
assembly = assembly.cut(inner_box)

# Step 8: Arm profile as polyline
# Points: [(0, 0.316484), (-0.056, 0.483119), (length/2, 0.613244), (length/2, 0.434708)]
poly_pts = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (length / 2, 0.613244),
    (length / 2, 0.434708)
]
# The polyline is defined in the XY plane (with Y up the base)
# We'll extrude along Y for width
arm_profile = (
    cq.Workplane('XY')
      .polyline(poly_pts)
      .close()
)
arm = arm_profile.extrude(width)

# Step 9: Place the arm. Since polyline y-coordinates already reference base (likely from base center),
# we might want to align the arm with the base in Y.
# For safety, translate the arm so its center in Y matches the base's center.
arm = arm.translate((0, 0, 0))  # No translation needed unless specified

# Union arm to assembly
assembly = assembly.union(arm)

# Step 10: Rotate and translate the assembly as required
# (No explicit rotation/translation details given, so we'll leave as-is)

# Export to STL
assembly.val().exportStl("Const.stl")