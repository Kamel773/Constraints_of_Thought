import cadquery as cq

# Trapezoid dimensions
base = 1.49593
_top = 0.910569
height = 0.382114
shift_x = 0.026423
extrude_width = 0.589754

# Vertices of the trapezoid, centered at origin before shift
# Bottom y = -height/2, top y = +height/2
b2 = base / 2
t2 = _top / 2
h2 = height / 2

# Order: lower left, lower right, upper right, upper left
points = [
    (-b2, -h2),   # bottom left
    (b2, -h2),    # bottom right
    (t2, h2),     # top right
    (-t2, h2)     # top left
]

# Shift all x coordinates by shift_x
shifted_points = [(x + shift_x, y) for x, y in points]

# Create the profile and extrude
result = (
    cq.Workplane("XY")
    .polyline(shifted_points)
    .close()
    .extrude(extrude_width)
)

result.val().exportStl("MCTS_with_Const.stl")
