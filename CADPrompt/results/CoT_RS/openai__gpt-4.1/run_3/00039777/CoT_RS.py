import cadquery as cq

# Dimensions
height = 0.103604
length = 0.725228
# Compute intermediate values for vertices
offset = length / 4 + 0.0155

def pentagon_like_points():
    # Vertices as described
    points = [
        (0, 0),  # 0
        (length, 0),  # 1
        (0.932436, offset),  # 2
        (1.05676, length / 2),  # 3
        (0.932436, length - offset),  # 4
        (length, length),  # 5
        (0, length)  # 6
    ]
    return points

# Create 2D pentagon-like profile
pentagon_profile = (
    cq.Workplane("XY")
    .polyline(pentagon_like_points())
    .close()
)

# Extrude the profile
solid = pentagon_profile.extrude(height)

# Optional orientation: translate so bottom face is on Z=0, center in XY
# (This is common for 3D printing and alignment)
# Compute centroid for translation if needed
bbox = solid.val().BoundingBox()
x_center = (bbox.xmax + bbox.xmin) / 2
y_center = (bbox.ymax + bbox.ymin) / 2
solid = solid.translate((-x_center, -y_center, 0))

# (Optional) rotate for desired orientation (example: no rotation)
# solid = solid.rotate((0,0,0), (0,0,1), 0)

# Export as STL
solid.val().exportStl("CoT_RS.stl")