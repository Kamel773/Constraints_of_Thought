import cadquery as cq

# Parameters
g_rect_length = 0.525    # rectangle length (x)
g_rect_width = 0.75      # rectangle width (y)
g_rect_height = 0.1125   # rectangle height (z)

trapezium_long_base = g_rect_length  # longer base (bottom, attached to rectangle)
trapezium_short_base = 0.3           # shorter base (top)
trapezium_height = g_rect_height     # trapezium height (vertical, same as rectangle height)

# 1. Create the base rectangle block
base = cq.Workplane("XY").box(g_rect_length, g_rect_width, g_rect_height, centered=(True, True, False))

# 2. Create the trapezium sketch
# We'll sketch the trapezium on the YZ plane, with its small base attached to the rectangle's top (z = g_rect_height)
# and aligned along the positive X axis (the long base at x=0, small base at x=trapezium_height)

# Coordinates of trapezium in 2D (YZ plane):
# Place the long base at y=0, from (-long_base/2, 0) to (long_base/2, 0)
# The short base is at y=trapezium_height, from (-short_base/2, trapezium_height) to (short_base/2, trapezium_height)

trapezium_pts = [
    (-trapezium_long_base/2, 0),
    ( trapezium_long_base/2, 0),
    ( trapezium_short_base/2, trapezium_height),
    (-trapezium_short_base/2, trapezium_height),
]

trapezium_wf = (
    cq.Workplane("YZ")
    .moveTo(*trapezium_pts[0])
    .lineTo(*trapezium_pts[1])
    .lineTo(*trapezium_pts[2])
    .lineTo(*trapezium_pts[3])
    .close()
)

# 3. Extrude the trapezium by the rectangle's width to create the prism
trapezium_prism = trapezium_wf.extrude(g_rect_width, both=False)

# 4. Position the trapezium prism so that its small base is attached to the top of the rectangle,
# and the long base is flush with the rectangle's top face.
# The small base is at y=trapezium_height in the YZ sketch, so we need to translate it in Z (upwards)
# so that the small base sits on top of the rectangle at z = g_rect_height.
# Since the extrusion is along X (YZ plane), we also need to center it along X.
# The Y position should match the rectangle's center.

# The trapezium is extruded along the X axis, so we need to rotate it or extrude along Y.
# But the description says extrude along the rectangle's width (Y axis). Let's remake the sketch on the XZ plane.

# Let's redo the trapezium in the XZ plane:
# Trapezium base (longer) at x=0, from (-long_base/2, 0) to (long_base/2, 0)
# Short base at x=trapezium_height, from (-short_base/2, trapezium_height) to (short_base/2, trapezium_height)

trapezium_pts_xz = [
    (-trapezium_long_base/2, 0),
    ( trapezium_long_base/2, 0),
    ( trapezium_short_base/2, trapezium_height),
    (-trapezium_short_base/2, trapezium_height),
]

trapezium_wf_xz = (
    cq.Workplane("XZ")
    .moveTo(*trapezium_pts_xz[0])
    .lineTo(*trapezium_pts_xz[1])
    .lineTo(*trapezium_pts_xz[2])
    .lineTo(*trapezium_pts_xz[3])
    .close()
)

# Extrude along Y (width)
trapezium_prism_xz = trapezium_wf_xz.extrude(g_rect_width)

# Now position the trapezium so its small base is attached to the rectangle's top face (z = g_rect_height),
# and it is centered along X and Y.
# The small base is at z = trapezium_height, so shift the prism up by (g_rect_height)
trapezium_translation_z = g_rect_height

# Both base and trapezium are centered at X=0, Y=0

trapezium_prism_xz = trapezium_prism_xz.translate((0, 0, trapezium_translation_z))

# 5. Combine the rectangle and trapezium prism
result = base.union(trapezium_prism_xz)

# 6. Export as STL
result.val().exportStl("CoT_RS.stl")
