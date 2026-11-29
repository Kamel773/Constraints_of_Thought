import cadquery as cq

# Parameters
col_width = 0.416667
horz_width = 0.083333
extrude_height = 0.475
hole_dia = 0.1375

# Geometry: Let's define the 'U' shape centered on the origin
# Let the outer width of the U be W, and the height of the uprights be H
# Since not specified, let's set upright height (leg length) = 0.6 units, and the outer width = 1.0 units
upright_height = 0.6
outer_width = 1.0
# The thickness of the base (horizontal section) is horz_width
# The uprights are col_width wide, and the center gap between uprights is (outer_width - 2*col_width)

# Points for the 'U' shape (starting bottom left, counter-clockwise):
# 1. Bottom left upright outer: (-outer_width/2, 0)
# 2. Top left upright outer: (-outer_width/2, upright_height)
# 3. Top left upright inner: (-(outer_width/2 - col_width), upright_height)
# 4. Bottom left upright inner: (-(outer_width/2 - col_width), horz_width)
# 5. Bottom right upright inner: ((outer_width/2 - col_width), horz_width)
# 6. Top right upright inner: ((outer_width/2 - col_width), upright_height)
# 7. Top right upright outer: (outer_width/2, upright_height)
# 8. Bottom right upright outer: (outer_width/2, 0)
# 9. Back to 1: (-outer_width/2, 0)

pts = [
    (-outer_width/2,        0),
    (-outer_width/2,        upright_height),
    (-(outer_width/2-col_width), upright_height),
    (-(outer_width/2-col_width), horz_width),
    ((outer_width/2-col_width), horz_width),
    ((outer_width/2-col_width), upright_height),
    (outer_width/2,         upright_height),
    (outer_width/2,         0)
]

# Make the 'U' profile
u_profile = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(extrude_height)
)

# The horizontal section is at y=0 to y=horz_width. The top face of the horizontal section is at y=horz_width, z=extrude_height/2 (top of extrusion).
# To find the center of the horizontal section's top, take x=0, y=(0+horz_width)/2 = horz_width/2
hole_center_y = horz_width/2
hole_center_x = 0
hole_center_z = extrude_height

# Select the horizontal top face by its location: It is the face at z=extrude_height, y in [0, horz_width]
# The safest is to work from the original sketch plane, then translate to the correct y
result = u_profile.faces(">Z").workplane(centerOption="CenterOfMass").center(hole_center_x, hole_center_y - upright_height/2).hole(hole_dia)

result.val().exportStl("MCTS_with_CoT.stl")