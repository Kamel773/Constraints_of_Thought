import cadquery as cq
import math

# Parameters
d_base = 0.150756    # base length
h_tri = 1.5          # height of triangle
extrude_height = 0.188445

# To make an isosceles triangle with nearly right angles at base,
# the top vertex should be only slightly offset from base center.
# Place base from (-d_base/2, 0) to (+d_base/2, 0), apex at (0, h_tri)

triangle_points = [
    (-d_base/2, 0),   # left base vertex
    (d_base/2, 0),    # right base vertex
    (0, h_tri)        # apex
]

# 1. Sketch triangle on XY plane
tri = (
    cq.Workplane("XY")
    .polyline(triangle_points)
    .close()
)
# 2. Extrude triangle by specified height
tri_3d = tri.extrude(extrude_height)
# 3. The base already lies on XY plane

# Export as STL
tri_3d.val().exportStl("MCTS.stl")