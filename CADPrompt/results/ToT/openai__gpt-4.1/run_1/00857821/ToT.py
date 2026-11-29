import cadquery as cq

# Dimensions
D = 0.374906  # diameter
H = 0.1875   # height

# Circle parameters
circle_center = (D/2, D*2 - 0.187124)
circle_radius = D/2

# Polygon points
poly_pts = [
    (0, 0),
    (0, D),
    ((D*0.7) + 0.01883 - 0.0001, D)
]

# Build the heart-shaped 2D profile
# Start the workplane, make the polygon, close it -> this puts a single 2D wire on the stack
heart_2d = (
    cq.Workplane("XY")
    .polyline(poly_pts)
    .close()
)
# Now union with the circle: use .add() to add wires together
heart_2d = heart_2d.add(
    cq.Workplane("XY").center(*circle_center).circle(circle_radius)
)

# Extrude to 3D
heart_solid = heart_2d.extrude(H)

# Center vertically along Z
heart_solid = heart_solid.translate((0, 0, -H/2))

# Export STL
heart_solid.val().exportStl("ToT.stl")