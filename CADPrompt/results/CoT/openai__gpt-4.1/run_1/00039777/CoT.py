import cadquery as cq

# Define the key dimensions
dx = 0.725228
extrude_height = 0.103604
# Calculate repeated values
yA = dx/4 + 0.0155  # 0.181307 + 0.0155 = 0.196807
yB = dx/2           # 0.362614
yC = dx - yA        # 0.528421

# Define the vertices in order (all points in the XY plane)
verts = [
    (0, 0),
    (dx, 0),
    (0.932436, yA),
    (1.05676, yB),
    (0.932436, yC),
    (dx, dx),
    (0, dx)
]

# Create the 2D profile
pentagon_like = (
    cq.Workplane("XY")
    .polyline(verts)
    .close()
)

# Extrude the profile to the specified height
solid = pentagon_like.extrude(extrude_height)

# Optionally translate and rotate for proper orientation.
# For example: center on origin and stand upright (if needed).
# Here, we center the object in X and Y, and rotate if desired.
# Calculate centroid offset
min_x = min([v[0] for v in verts])
max_x = max([v[0] for v in verts])
min_y = min([v[1] for v in verts])
max_y = max([v[1] for v in verts])
x_center = (min_x + max_x) / 2
y_center = (min_y + max_y) / 2

solid = solid.translate((-x_center, -y_center, 0))

# Export to STL
solid.val().exportStl("CoT.stl")
