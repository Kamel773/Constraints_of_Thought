import cadquery as cq

# Step 1: Create the base box
length = 1.10769
width = 0.474725
height = 0.18989
base = cq.Workplane("XY").box(length, width, height)

# Step 2 & 3: Add a cylinder on top, partially protruding from the base
cyl_diameter = length / 2
cyl_height = width
cyl_center_x = length - cyl_diameter/2
cyl_center_y = width / 2
cyl_base_z = height
cylinder = (
    cq.Workplane("XY")
    .workplane(offset=cyl_base_z)
    .center(cyl_center_x - length/2, cyl_center_y - width/2)
    .circle(cyl_diameter/2)
    .extrude(cyl_height)
)

assembly = base.union(cylinder)

# Step 4: Add connector box on top of the cylinder, centered
conn_length = cyl_diameter
conn_width = cyl_diameter
conn_height = cyl_height / 2
conn_base_z = cyl_base_z + cyl_height
connector = (
    cq.Workplane("XY")
    .workplane(offset=conn_base_z)
    .center(cyl_center_x - length/2, cyl_center_y - width/2)
    .box(conn_length, conn_width, conn_height, centered=(True, True, False))
)

assembly = assembly.union(connector)

# Step 5: Subtract inner cylinder (through-hole)
inner_cyl_diameter = 0.194358
inner_cyl_height = conn_height + cyl_height + 0.1  # a bit extra to ensure it cuts through
inner_cyl_base_z = cyl_base_z
inner_cylinder = (
    cq.Workplane("XY")
    .workplane(offset=inner_cyl_base_z)
    .center(cyl_center_x - length/2, cyl_center_y - width/2)
    .circle(inner_cyl_diameter/2)
    .extrude(inner_cyl_height)
)
assembly = assembly.cut(inner_cylinder)

# Step 6: Subtract inner box through the center of cylinder and connector
inner_box_size = inner_cyl_diameter
inner_box_height = inner_cyl_height
inner_box = (
    cq.Workplane("XY")
    .workplane(offset=inner_cyl_base_z)
    .center(cyl_center_x - length/2, cyl_center_y - width/2)
    .box(inner_box_size, inner_box_size, inner_box_height, centered=(True, True, False))
)
assembly = assembly.cut(inner_box)

# Step 7: Create the arm profile (polyline), extrude along width
arm_points = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (length/2, 0.613244),
    (length/2, 0.434708)
]
# Translate arm profile so it starts at x=0 relative to base origin
delta_x = -length/2
arm_profile = [ (x+delta_x, y - width/2) for (x,y) in arm_points ]
arm = (
    cq.Workplane("XY")
    .polyline(arm_profile)
    .close()
    .extrude(width)
)
assembly = assembly.union(arm)

# Step 8: Apply any required rotation or translation (example: none; modify as needed)
# For demonstration, let's align the base bottom at Z=0 (already is), and no rotation
# If needed, you could apply: assembly = assembly.rotate((0,0,0),(0,0,1),angle).translate((dx,dy,dz))

# Export
assembly.val().exportStl("Const.stl")