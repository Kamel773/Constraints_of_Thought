import cadquery as cq

# Parameters
dx = 1.10769  # base length
dy = 0.474725  # base width
dz = 0.18989  # base height

cyl_d = dx / 2  # cylinder dia
cyl_h = dy      # cylinder height

conn_w = cyl_d  # connector box width (same as cylinder diameter)
conn_h = cyl_h / 2  # connector box height
conn_d = cyl_d      # connector box depth (same as diameter)

inner_cyl_d = 0.194358
inner_cyl_h = dz + cyl_h + conn_h  # long enough to cut through

# Create base box
base = cq.Workplane("XY").box(dx, dy, dz)

# Cylinder, placed so it partially protrudes from the base (let's shift center by cyl_d/2 in +X)
cyl_offset_x = dx/2 - cyl_d/2 + cyl_d*0.15  # adjust 0.15 for partial protrusion
cylinder = (
    cq.Workplane("XY")
    .workplane(offset=dz/2)
    .center(cyl_offset_x, 0)
    .circle(cyl_d/2)
    .extrude(cyl_h)
)

# Connector box, centered on cylinder top
connector = (
    cq.Workplane("XY")
    .workplane(offset=dz/2 + cyl_h)
    .center(cyl_offset_x, 0)
    .box(conn_w, conn_d, conn_h, centered=(True,True,False))
)

# Combine base, cylinder, and connector
part = base.union(cylinder).union(connector)

# Subtract inner cylinder (centered on main cylinder)
part = part.cut(
    cq.Workplane("XY")
    .workplane(offset=dz/2)
    .center(cyl_offset_x, 0)
    .circle(inner_cyl_d/2)
    .extrude(inner_cyl_h)
)

# Subtract inner box (same as inner cylinder diameter, passes through cylinder and connector, centered)
part = part.cut(
    cq.Workplane("XY")
    .workplane(offset=dz/2)
    .center(cyl_offset_x, 0)
    .box(inner_cyl_d, inner_cyl_d, inner_cyl_h, centered=(True,True,False))
)

# Polyline arm points (X,Y)
arm_points = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (dx/2, 0.613244),
    (dx/2, 0.434708),
]

# Create arm profile
arm_profile = (
    cq.Workplane("XY")
    .polyline(arm_points)
    .close()
)
# Extrude arm along width
arm = arm_profile.extrude(dy)

# Position arm (Y center)
arm = arm.translate((0, 0, dz/2))  # raise to sit on base
arm = arm.rotate((0,0,0), (0,0,1), 0)  # adjust angle if needed

# Add arm to main part
part = part.union(arm)

# Final alignment / rotation (example: rotate 180deg about X to flip)
final = part.rotate((0,0,0), (1,0,0), 0)  # Set to 0deg, adjust as required

# Export
final.val().exportStl("ToT.stl")