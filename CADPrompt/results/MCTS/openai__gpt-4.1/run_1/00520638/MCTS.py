import cadquery as cq

# Dimensions
base_length = 1.10769
base_width = 0.474725
base_height = 0.18989

cyl_diam = base_length / 2  # 0.553845
cyl_radius = cyl_diam / 2
cyl_height = base_width      # 0.474725

conn_box_size = cyl_diam    # 0.553845
conn_box_height = cyl_height / 2  # 0.2373625

inner_cyl_diam = 0.194358
inner_cyl_radius = inner_cyl_diam / 2

# Polyline arm points (xy, to be extruded along z)
polyline_pts = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (base_length/2, 0.613244),
    (base_length/2, 0.434708)
]

# 1. Base box
base = cq.Workplane("XY").box(base_length, base_width, base_height)

# 2. Cylinder (partially protruding from base)
# Let's position the cylinder so that its axis is parallel to Z,
# and its base is aligned with the top of the base box, but it partially protrudes (shift along Y).
# We'll shift it along Y so it hangs off the side a bit.
# For 'partially protrudes', let's center it in X, and shift in Y so that ~1/3rd of its cross-section overhangs.
cyl_x = 0  # Centered in X
cyl_y = (base_width/2) - (cyl_radius * 0.7)  # 0.7 controls protrusion fraction
cyl_z = (base_height/2) + (cyl_height/2)    # On top of base box

cylinder = (
    cq.Workplane("XY")
    .center(cyl_x, cyl_y)
    .workplane(offset=cyl_z)
    .circle(cyl_radius)
    .extrude(cyl_height, both=False)
)

# 3. Connector box, centered on top of the cylinder
conn_x = 0
conn_y = cyl_y
conn_z = cyl_z + (cyl_height/2) + (conn_box_height/2)

connector = (
    cq.Workplane("XY")
    .center(conn_x, conn_y)
    .workplane(offset=conn_z)
    .box(conn_box_size, conn_box_size, conn_box_height, centered=(True, True, True))
)

# 4. Combine base, cylinder, and connector
part = base.union(cylinder).union(connector)

# 5. Subtract inner cylinder (hole through cylinder and connector, centered)
# The hole should pass through the cylinder and connector. Place at same center as cylinder/connector.
hole_length = cyl_height + conn_box_height + 2*base_height  # Ensure it cuts through all
inner_cyl = (
    cq.Workplane("XY")
    .center(cyl_x, cyl_y)
    .workplane(offset=cyl_z)
    .circle(inner_cyl_radius)
    .extrude(hole_length, both=True)
)
part = part.cut(inner_cyl)

# 6. Subtract inner box (same as inner_cyl diameter, centered, cuts through cylinder and connector)
inner_box_w = inner_cyl_diam
inner_box_l = inner_cyl_diam
inner_box_h = hole_length
inner_box = (
    cq.Workplane("XY")
    .center(cyl_x, cyl_y)
    .workplane(offset=cyl_z)
    .box(inner_box_w, inner_box_l, inner_box_h, centered=(True, True, True))
)
part = part.cut(inner_box)

# 7. Add polyline arm extruded along width of the base
# Place the arm sketch on the XY plane, extrude in +Z direction by base_width
# The polyline is in the X-Y plane, but we must ensure its location matches the rest of the part.
# To attach the arm to the side, we can set its Z to mid-height of the base box.
# We'll extrude along the Y axis (width of the base)
arm_height = base_width

# To ensure the extrusion is along base_width, we will extrude along Y, so sketch on XZ plane
# Shift the polyline up to match the base's top, if needed
arm_sketch = (
    cq.Workplane("XY")
    .polyline(polyline_pts)
    .close()
    .extrude(arm_height, both=False)
)
part = part.union(arm_sketch)

# 8. Final orientation/translation if needed
# For demonstration, let's move base so the bottom sits at Z=0
bbox = part.val().BoundingBox()
minz = bbox.zmin
part = part.translate((0,0,-minz))

# 9. Export to STL
part.val().exportStl("MCTS.stl")