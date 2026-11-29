import cadquery as cq

# Parameters
g_rect = 0.525    # Rectangle length (X)
w_rect = 0.75     # Rectangle width (Y)
h_rect = 0.1125   # Rectangle height (Z)

long_base = g_rect       # Trapezium longer base
short_base = 0.3         # Trapezium shorter base
trap_height = h_rect     # Trapezium height (Z)

# Build the base rectangle block
base = (
    cq.Workplane("XY")
    .box(g_rect, w_rect, h_rect, centered=(True, True, False))
)

# Calculate the position for the trapezium profile
# The rectangle block bottom is at Z=0, top at Z=h_rect
# We'll sketch trapezium in the XZ plane, extrude along Y, and align its small base with the rectangle's top front long edge.

# Trapezium points (in XZ, origin will be at the center of the small base)
# Small base at Z=0, long base at Z=trap_height
p0 = (-short_base/2, 0)                        # left of small base
p1 = (short_base/2, 0)                         # right of small base
p2 = (long_base/2, trap_height)                # right of long base
p3 = (-long_base/2, trap_height)               # left of long base
trapezium_pts = [p0, p1, p2, p3]

# The small base must be attached to the front long edge of the rectangle's top face
# The rectangle's top face is at Z=h_rect, so after extrusion, the trapezium needs to be positioned at Z=h_rect
# and its small base at that level.
# The center Y of the rectangle is 0, so to attach to the front edge, we move by -w_rect/2 (front edge in -Y)

# Build the trapezium as a thin prism, then extrude along Y
trapezium = (
    cq.Workplane("XZ")
    .polyline(trapezium_pts)
    .close()
    .extrude(w_rect, both=False)   # extrude in +Y from Y=0 to Y=w_rect
)
# Translate the trapezium so that:
# - Its small base sits at Z=h_rect
# - Its Y position starts at -w_rect/2 (the front edge of the rectangle)
# - Its X center aligns with the rectangle's center
trapezium = trapezium.translate((0, -w_rect/2, h_rect))

# Combine the base and trapezium
tiered_object = base.union(trapezium)

# Export as STL
tiered_object.val().exportStl("CoT.stl")