import cadquery as cq

# Rectangle (base block) parameters
rect_length = 0.525    # X direction
rect_width = 0.75      # Y direction
rect_height = 0.1125   # Z (extrude)

# Trapezium (tier) parameters
trap_long_base = rect_length         # Along X
trap_short_base = 0.3                # Along X
trap_height = rect_height            # Along Z
trap_width = rect_width              # Along Y, same as rectangle

# Start with the rectangular base, centered at (0,0,0)
rect = (
    cq.Workplane("XY")
    .box(rect_length, rect_width, rect_height, centered=(True, True, False))
)

# Calculate the Y position for the trapezium:
# Place the trapezium so that its short base is aligned with the rectangle's top face and at one long edge (along -X to +X, Y = -rect_width/2)

# Vertices of the trapezium in local 2D coordinates (XY):
# Place short base at Y = 0, long base at Y = trap_height
# We'll extrude along Y later (so this is XZ plane, then extrude along Y)
# So, in XZ:
trap_points = [
    (-trap_short_base/2, 0),                  # Left of short base
    ( trap_short_base/2, 0),                  # Right of short base
    ( trap_long_base/2, trap_height),         # Right of long base
    (-trap_long_base/2, trap_height),         # Left of long base
]

# Now, create the trapezium on the XZ plane, with its short base at Z=0
trapezium = (
    cq.Workplane("XZ")
    .polyline(trap_points)
    .close()
    .extrude(trap_width, both=False)   # Extrude in Y, same as rect_width
)

# Position the trapezium so its short base sits on top of the rectangle (at Z = rect_height),
# and so its short base is aligned with the rectangle's long edge at Y = -rect_width/2.
# Since we extruded both objects from their centers in Y, both are centered in Y by default.

# The rectangle's top face Z = rect_height
# The trapezium's short base is at Z = 0, so translate it up by rect_height
# The rectangle's center is at Z=rect_height/2; the trapezium's bottom is at Z=0
# No X adjustment is needed, since both are centered in X

trapezium = trapezium.translate((0, 0, rect_height))

# Combine both solids
result = rect.union(trapezium)

# Export as STL
result.val().exportStl("ToT.stl")