import cadquery as cq

# Base box dimensions
base_length = 1.10769
base_width = 0.474725
base_height = 0.18989

# Cylinder dimensions
cyl_diameter = base_length / 2  # ~0.553845
cyl_height = base_width         # 0.474725
cyl_radius = cyl_diameter / 2

# Connector box dimensions
conn_width = cyl_diameter        # same as cylinder's diameter
conn_height = cyl_height / 2     # half the cylinder's height
conn_length = cyl_diameter       # square footprint

# Inner cylinder (cut) dimensions
inner_cyl_diameter = 0.194358
inner_cyl_radius = inner_cyl_diameter / 2

# Inner box (cut) dimensions
inner_box_length = inner_cyl_diameter
inner_box_width = inner_cyl_diameter
inner_box_height = conn_height + cyl_height + 2 * base_height  # Ensure through cut

# Polyline arm definition
arm_pts = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (base_length / 2, 0.613244),
    (base_length / 2, 0.434708),
]
arm_extrude = base_width

# Start building
# 1. Base box
part = cq.Workplane("XY").box(base_length, base_width, base_height)

# 2. Cylinder, partially protruding from base
# Place cylinder so that its bottom is at top of base, and shifted so it partially protrudes
# We'll offset it along X so that its center is at (base_length/2 + offset, base_width/2)
# Let's make it protrude by 1/4 of its diameter off the positive X side
cyl_offset_x = base_length/2 + cyl_radius / 2
cyl_center_y = base_width / 2
cyl_base_z = base_height / 2 + cyl_height / 2   # top of base + half of cyl height

cylinder = (
    cq.Workplane("XY")
    .center(cyl_offset_x - base_length/2, 0)
    .workplane(offset=base_height/2)
    .circle(cyl_radius)
    .extrude(cyl_height)
)

part = part.union(cylinder)

# 3. Connector box on top of the cylinder (centered)
conn_center_z = base_height + cyl_height + conn_height / 2 - base_height / 2
conn_center_x = cyl_offset_x - base_length/2
conn_center_y = 0
connector = (
    cq.Workplane("XY")
    .center(conn_center_x, conn_center_y)
    .workplane(offset=base_height + cyl_height)
    .box(conn_length, conn_width, conn_height, centered=(True, True, True))
)
part = part.union(connector)

# 4. Subtract inner cylinder (hole) through cylinder and connector
# Align with cylinder's center
hole_cyl_height = conn_height + cyl_height + base_height
hole_cyl = (
    cq.Workplane("XY")
    .center(conn_center_x, conn_center_y)
    .workplane(offset=base_height)
    .circle(inner_cyl_radius)
    .extrude(hole_cyl_height)
)
part = part.cut(hole_cyl)

# 5. Subtract inner box through center of cylinder/connector
hole_box = (
    cq.Workplane("XY")
    .center(conn_center_x, conn_center_y)
    .workplane(offset=base_height)
    .box(inner_box_length, inner_box_width, inner_box_height, centered=(True, True, False))
)
part = part.cut(hole_box)

# 6. Add arm: Polyline, extruded along width, attached to base or assembly
# Place arm so that its points are relative to the origin at (0,0) (corner of base)
# We'll extrude along Y (width direction)
# Start sketch at base's XY origin, extrude along Y
arm_sketch = (
    cq.Workplane("XY")
    .moveTo(arm_pts[0][0], arm_pts[0][1])
    .polyline(arm_pts[1:])
    .close()
)
# Extrude arm along Y (width), and align so that its Y range matches base's width
arm = arm_sketch.extrude(arm_extrude)
part = part.union(arm)

# 7. Final alignment and rotation as needed (not specified, so default orientation)

# Export the model
part.val().exportStl("MCTS.stl")