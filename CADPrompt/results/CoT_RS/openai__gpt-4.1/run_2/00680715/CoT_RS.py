import cadquery as cq

# Parameters
d_outer = 1.5  # Outer diameter
height = 0.00656  # Height
thickness = 0.203459  # Thickness to subtract twice

d_inner = d_outer - 2 * thickness  # Inner diameter (central hole)
r_outer = d_outer / 2
r_inner = d_inner / 2

# Create the cylindrical ring (centered at origin)
ring = (
    cq.Workplane('XY')
    .circle(r_outer)
    .circle(r_inner)
    .extrude(height)
)

# Extrude (i.e., move) along x-axis so center aligns with midpoint of height
# The ring's central axis is already at the origin (centered in XY), but height extrudes along +Z
# So, to move the center of the ring to Z=height/2 (so the midpoint of its height is at Z=0),
# we need to translate by -height/2 in Z.
# Since the request says extrude along x-axis, perhaps it means to move along x so the ring is centered along x.
# But since the ring is already centered at origin along x and y, and extruded along z, we can interpret this
# as moving the ring so its central axis lies along the x-axis (i.e., rotate), or as simply leaving it centered.
# To 'extrude along the x-axis', we can rotate the ring so its axis is aligned with the x-axis.
# Let's rotate the ring 90 degrees about the Y-axis so that its axis is along the x-axis.
ring = ring.rotate((0, 0, 0), (0, 1, 0), 90)

# Now, move the ring so its center (along the x-axis) aligns with the midpoint of its height
# Since the ring's profile is centered at the origin, after rotation, its center is still at the origin
# and the height is now along x-axis. The midpoint of the height is at x=height/2.
ring = ring.translate((height/2, 0, 0))

# Export to STL
ring.val().exportStl("CoT_RS.stl")