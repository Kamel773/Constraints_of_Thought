import cadquery as cq

# PARAMETERS
base_length = 1.10769
base_width = 0.474725
base_height = 0.18989

cyl_diameter = base_length / 2.0  # 0.553845
cyl_height = base_width           # 0.474725

connector_size = cyl_diameter     # 0.553845 (length and width)
connector_height = cyl_height / 2 # 0.2373625

inner_cyl_diameter = 0.194358
inner_cyl_height = cyl_height + connector_height + 0.01 # a little extra to ensure cut

inner_box_size = inner_cyl_diameter
inner_box_height = inner_cyl_height # same as inner cylinder

# 1. Create base box
base = cq.Workplane("XY").box(base_length, base_width, base_height)

# 2. Add cylinder on top of the base
# Cylinder axis is along Z, sitting on top of base, partially protruding
delta = cyl_diameter/2 - 0.01 # small overlap to ensure solid union
cyl_center_x = 0
cyl_center_y = (base_width/2) + (cyl_diameter/2) - delta
cyl_center_z = base_height/2 + cyl_height/2
cylinder = (
    cq.Workplane("XY")
      .center(cyl_center_x, cyl_center_y)
      .workplane(offset=base_height/2)
      .circle(cyl_diameter/2)
      .extrude(cyl_height)
)

# 3. Add connector box on top of the cylinder
connector_center_z = base_height + cyl_height + connector_height/2
connector = (
    cq.Workplane("XY")
      .center(cyl_center_x, cyl_center_y)
      .workplane(offset=base_height + cyl_height)
      .box(connector_size, connector_size, connector_height, combine=False)
)

# 4. Combine base, cylinder, and connector
assembly = base.union(cylinder).union(connector)

# 5. Subtract inner cylinder (cut through cylinder+connector)
inner_cyl = (
    cq.Workplane("XY")
      .center(cyl_center_x, cyl_center_y)
      .workplane(offset=base_height/2)
      .circle(inner_cyl_diameter/2)
      .extrude(inner_cyl_height, both=True)
)
assembly = assembly.cut(inner_cyl)

# 6. Subtract inner box (same center, same height as inner cylinder)
inner_box = (
    cq.Workplane("XY")
      .center(cyl_center_x, cyl_center_y)
      .workplane(offset=base_height/2)
      .box(inner_box_size, inner_box_size, inner_box_height, centered=(True, True, True))
)
assembly = assembly.cut(inner_box)

# 7. Add the extruded arm
# Polyline points (X, Y):
polyline_points = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (base_length/2, 0.613244),
    (base_length/2, 0.434708)
]
# The arm profile is on XY, extrude along Y (width of base)
# Place base of polyline at same Y as base's Y center
arm_profile = (
    cq.Workplane("XY")
      .polyline(polyline_points)
      .close()
      .extrude(base_width)
)
assembly = assembly.union(arm_profile)

# 8. Rotate/translate for final alignment
# (The CoT says to align as required; here we keep as constructed, or you can adjust)
# For demonstration, let's center the entire model at the origin on XY and Z min at zero
bbox = assembly.val().BoundingBox()
x_center = (bbox.xmax + bbox.xmin)/2

# Move so XY center at origin, Z min at zero
assembly = assembly.translate((-x_center, -base_width/2, -bbox.zmin))

# Export
assembly.val().exportStl("Const.stl")