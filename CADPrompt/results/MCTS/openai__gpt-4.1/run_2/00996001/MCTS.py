import cadquery as cq

# Parameters
col_width = 0.416667    # Width of each vertical column
horiz_width = 0.083333  # Width of the horizontal section
height = 0.475          # Height of the U (extrusion in Y)
hole_diam = 0.1375      # Diameter of the central hole

col_depth = col_width   # Make columns square for clarity
horiz_length = 2 * col_width + horiz_width  # Total width of the U

U_width = 2 * col_width + horiz_width
U_height = height
thickness = col_depth  # U thickness/depth in Z

dx = U_width / 2
# For convenience, set y=0 at the BOTTOM of the U
x0 = -dx
x1 = x0 + col_width
x2 = x1 + horiz_width
x3 = x2 + col_width

y0 = 0
crossbar_bottom = U_height - col_depth
y2 = U_height

# OUTER rectangle defining the outer U boundary
outer_profile = [
    (x0, y0),
    (x0, y2),
    (x3, y2),
    (x3, y0),
    (x0, y0)
]
# INNER rectangle to cut out the central gap
gap_x0 = x1
gap_x1 = x2
inner_profile = [
    (gap_x0, crossbar_bottom),
    (gap_x0, y2),
    (gap_x1, y2),
    (gap_x1, crossbar_bottom),
    (gap_x0, crossbar_bottom)
]

# Build the U shape: the right way in CadQuery is to build a face via .polyline()/.close() for each wire, then .extrude()
# So, we use .workplane().polyline().close(), then .polyline().close() for each wire (outer, then holes), then .extrude()

result = (
    cq.Workplane('XY')
    .polyline(outer_profile).close()
    .polyline(inner_profile).close()
    .extrude(thickness)
)

# The top face for the hole is at y=U_height, z=thickness/2 (centered in Z)
# Center point for the face selector: (0, U_height, thickness/2)
faces_at_top = result.faces(cq.NearestToPointSelector((0, U_height, thickness/2)))

# Cut the hole in the top face
result = (
    faces_at_top
    .workplane(centerOption='CenterOfMass')
    .hole(hole_diam)
)

# Export to STL
result.val().exportStl("MCTS.stl")