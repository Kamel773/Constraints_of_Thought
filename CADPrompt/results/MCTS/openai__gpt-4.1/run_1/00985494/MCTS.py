import cadquery as cq

# Parameters
base_length = 0.495408  # length of bottom of trapezium
top_length = 0.148743   # length of top of trapezium
height = 0.233091       # height of trapezium
width = 0.744939        # extrusion width (prism depth)

# Calculate trapezium corner coordinates (centered at origin)
h2 = height / 2
base2 = base_length / 2
top2 = top_length / 2

# The four vertices of the trapezium (starting bottom-left, CCW):
# Bottom edge: y = -h2, from x = -base2 to x = +base2
# Top edge:    y = +h2, from x = -top2  to x = +top2
points = [
    (-base2, -h2),  # bottom left
    (base2, -h2),   # bottom right
    (top2, h2),     # top right
    (-top2, h2)     # top left
]

# Create the trapezium sketch
trapezium = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

# Extrude symmetrically about the central plane (origin)
prism = trapezium.extrude(width, both=True)

# Export as STL
prism.val().exportStl("MCTS.stl")