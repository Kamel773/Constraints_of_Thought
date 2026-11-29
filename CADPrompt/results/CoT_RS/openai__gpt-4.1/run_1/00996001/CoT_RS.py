import cadquery as cq

# Parameters
total_width = 1.0                # Total width of the table (arbitrary, can be scaled)
leg_width = 0.416667             # Width of each leg (vertical section)
horiz_width = 0.083333           # Width of the horizontal section (between legs)
height = 0.475                   # Height of extrusion
hole_dia = 0.1375                # Diameter of the hole
thickness = 0.083333             # Thickness of the 'U' shape (depth into the screen)

# Calculate points for the 'U'-shaped profile (2D sketch)
# The 'U' will be drawn on the XY plane, with the legs extending in +Y from the base (horizontal section at bottom)
# Let's make the outer width: total_width
# Legs are each leg_width wide, horizontal section is horiz_width wide, total_width = 2*leg_width + horiz_width
# We'll construct the profile in a counter-clockwise fashion
p0 = (-total_width / 2, 0)  # Bottom left corner
p1 = (-(horiz_width / 2 + leg_width), 0)
p2 = (-(horiz_width / 2 + leg_width), height)
p3 = (-(horiz_width / 2), height)
p4 = (-(horiz_width / 2), thickness)
p5 = ((horiz_width / 2), thickness)
p6 = ((horiz_width / 2), height)
p7 = ((horiz_width / 2 + leg_width), height)
p8 = ((horiz_width / 2 + leg_width), 0)
p9 = (total_width / 2, 0)

# Now, connect the points: p1->p2->p3->p4->p5->p6->p7->p8
# But let's build the 2D profile using a Polyline
profile = [p1, p2, p3, p4, p5, p6, p7, p8, p1]

# Create the 2D sketch
u_shape = (
    cq.Workplane("XY")
    .polyline(profile)
    .close()
    .extrude(thickness)
)

# Now, the 'tabletop' is at Y = thickness, so we want to place a hole at the center of the horizontal section
# Find the center of the horizontal section: it's at (0, thickness/2, height)
# But since the 'horizontal section' is at the bottom of the U (thickness direction),
# and the 'table' is upside-down, the tabletop is the bottom face after extrusion.
# So, to place a hole at the center of the horizontal section, we need to locate it at (0, thickness/2, thickness/2)

# Find the midpoint of the horizontal section in XY
hole_x = 0
hole_y = thickness / 2
hole_z = 0.001  # Slightly above the bottom face to avoid ambiguity

# Drill the hole through the thickness
result = (
    u_shape
    .faces("<Y").workplane(centerOption="CenterOfBoundBox")
    .center(hole_x, 0)
    .hole(hole_dia)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")