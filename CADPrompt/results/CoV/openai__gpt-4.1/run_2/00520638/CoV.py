import cadquery as cq
length = 1.10769
width = 0.474725
height = 0.18989
cyl_d = length / 2
cyl_h = width
conn_box_h = cyl_h / 2
inner_cyl_d = 0.194358
arm_pts = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (length / 2, 0.613244),
    (length / 2, 0.434708)
]

# Create the base box
base = cq.Workplane('XY').box(length, width, height)

# Create the cylinder
cyl_x = length / 4
cyl_z = height / 2 + cyl_h / 2
cyl = cq.Workplane('XY').center(cyl_x, 0).workplane(offset=height/2).circle(cyl_d/2).extrude(cyl_h)

# Create the connection box (removed unsupported 'center' keyword)
conn_z = height / 2 + cyl_h + conn_box_h / 2
conn = cq.Workplane('XY').center(cyl_x, 0).workplane(offset=conn_z).box(cyl_d, cyl_d, conn_box_h)

# Assemble base, cylinder, and connection
assembly = base.union(cyl).union(conn)

# Inner cylindrical cutout (removed unsupported 'center' keyword in extrude)
inner_cyl = cq.Workplane('XY').center(cyl_x, 0).workplane(offset=height/2).circle(inner_cyl_d/2).extrude(cyl_h+conn_box_h*2)

# Inner box cutout (removed unsupported 'center' keyword in extrude)
inner_box = cq.Workplane('XY').center(cyl_x, 0).workplane(offset=height/2+cyl_h/2+conn_box_h/2).rect(inner_cyl_d, inner_cyl_d).extrude(cyl_h+conn_box_h*2)

assembly = assembly.cut(inner_cyl).cut(inner_box)

# Arm profile
arm_profile = cq.Workplane('XY').polyline(arm_pts).close()
arm = arm_profile.extrude(width)
arm = arm.translate((0, 0, -height/2))

result = assembly.union(arm)

result.val().exportStl('CoV.stl')