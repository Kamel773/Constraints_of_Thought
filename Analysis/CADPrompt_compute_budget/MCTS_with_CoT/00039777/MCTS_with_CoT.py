import cadquery as cq
import math

# Dimensions
height = 0.103604
length = 0.725228
# Compute intermediate values for points
quarter = length / 4
half = length / 2
extra = 0.0155

# Vertices as given
pts = [
    (0, 0),
    (length, 0),
    (0.932436, quarter + extra),
    (1.05676, half),
    (0.932436, length - (quarter + extra)),
    (length, length),
    (0, length)
]

# Create 2D pentagon-like profile
wp = cq.Workplane("XY").polyline(pts).close()
# Extrude the profile
solid = wp.extrude(height)

# Find centroid
center = solid.val().BoundingBox().center
# Translate so that the base lies on the XY plane and centroid is at the origin
# The base is at Z=0, so translate by (-center.x, -center.y, -center.z)
solid = solid.translate((-center.x, -center.y, -center.z))

# Export to STL
solid.val().exportStl("MCTS_with_CoT.stl")