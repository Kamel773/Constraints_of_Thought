import cadquery as cq

# Parameters
g_length = 0.333333  # length of rectangle (X)
g_width = 0.066667   # width of rectangle (Y)
g_height = 0.083333  # height of rectangle (Z)
cyl_radius = 0.022222
cyl_height = 0.666667

# Create base rectangle block
result = (
    cq.Workplane("XY")
    .rect(g_length, g_width)
    .extrude(g_height)
)

# Position of cylinder: very close to one of the short edges (width direction), centered along length
# We'll place the center of the cylinder so that its edge is flush with the rectangle edge (short side)
# So its center is offset from the rectangle edge by its radius along Y
# Place at (X, Y, Z): (0, +Y_edge, +top face)

# Rectangle top face is at Z = g_height
# Choose positive Y edge (arbitrary, could be negative as well)
y_cyl = (g_width / 2) - cyl_radius  # very close to edge, but still fully sitting on rectangle
y_cyl = (g_width / 2) - cyl_radius * 0.5  # make it 'very close', but not flush, to avoid overhangs
x_cyl = 0.0  # center along length
z_cyl = g_height  # on top face

# Add the cylinder
result = (
    result
    .faces("+Z")
    .workplane()
    .center(x_cyl, y_cyl)
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")