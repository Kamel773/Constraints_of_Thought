import cadquery as cq

# Parameters
diameter = 0.955953
width = 0.295686
trap_base = 0.163062  # both top and bottom lengths
offset = 0.698688
trap_height = diameter - offset  # height of the trapezium

# Calculate positions for trapezium (isosceles, top centered at top of circle)
radius = diameter / 2
trap_y_top = radius  # y position at the very top of the circle
trap_y_bottom = trap_y_top - trap_height  # y position at bottom of trapezium
trap_x_left = -trap_base / 2
trap_x_right = trap_base / 2

# Define the points of the trapezium (on the face to cut)
trapezium_pts = [
    (trap_x_left, trap_y_top),
    (trap_x_right, trap_y_top),
    (trap_x_right, trap_y_bottom),
    (trap_x_left, trap_y_bottom)
]

# Build the 3D circle solid
solid = (
    cq.Workplane("XY")
    .circle(radius)
    .extrude(width)
)

# On the top face (">Y"), cut the trapezium shape down through the part
# Fix: select only ONE face, not possibly multiple faces
result = (
    solid
    .faces(">Y").val().workplane(centerOption="CenterOfMass")
    .polyline(trapezium_pts)
    .close()
    .cutBlind(-width)
)

# Translate to center as required
result = result.translate((0, width / 2, -0.272116))

# Export as STL
result.val().exportStl("CoT_RS.stl")
