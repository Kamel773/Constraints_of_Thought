import cadquery as cq

# Parameters
length = 1.10769
width = 0.474725
height = 0.18989

base = cq.Workplane('XY').box(length, width, height)

# Cylinder: diameter = half the length, height = width
cyl_dia = length / 2.0
cyl_height = width
# The cylinder partially protrudes from the base, let's position its center so that it overhangs
# We'll align its center along X so that half is on the base and half is outside (move center by (length/4) along X)
cyl_x_offset = (length / 2.0) - (cyl_dia / 2.0)  # This puts its center at length/4 from base's center
cylinder = (
    cq.Workplane('XY')
    .workplane(offset=height/2)  # On top of base
    .center(cyl_x_offset, 0)
    .circle(cyl_dia/2)
    .extrude(cyl_height)
)

# Connector box: size = cyl_dia x cyl_dia x (cyl_height/2), centered on top of cylinder
conn_box = (
    cq.Workplane('XY')
    .workplane(offset=height + cyl_height)
    .center(cyl_x_offset, 0)
    .box(cyl_dia, cyl_dia, cyl_height/2, centered=(True, True, False))
)

# Combine main solids
part = base.union(cylinder).union(conn_box)

# Subtractions:
# Inner cylinder: diameter = 0.194358, same axis as main cylinder, through all
inner_cyl_dia = 0.194358
inner_cyl = (
    cq.Workplane('XY')
    .center(cyl_x_offset, 0)
    .circle(inner_cyl_dia/2)
    .extrude(height + cyl_height + cyl_height/2 + 1, both=True)
)

# Inner box: dims = (inner_cyl_dia, inner_cyl_dia, total height), positioned through center of cylinder/connector
inner_box_height = height + cyl_height + cyl_height/2 + 1
inner_box = (
    cq.Workplane('XY')
    .center(cyl_x_offset, 0)
    .box(inner_cyl_dia, inner_cyl_dia, inner_box_height, centered=(True, True, True))
)

part = part.cut(inner_cyl).cut(inner_box)

# Arm: polyline given, extruded along width of base
arm_pts = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (length/2, 0.613244),
    (length/2, 0.434708)
]

# Arm is extruded along width, so initial sketch is in X-Y, extrude along Y
# Place arm origin at base's center (0,0). Let's put its Z at the top of the base
arm_profile = cq.Workplane('XY').polyline(arm_pts).close()
arm = (
    arm_profile
    .workplane(offset=height)
    .extrude(width)
)

part = part.union(arm)

# (Optional) Rotate/translate the entire assembly as needed
# Example: rotate to bring cylinder axis vertical (if needed), or translate
# Here, let's leave as is

# Export
part.val().exportStl("CoT.stl")
