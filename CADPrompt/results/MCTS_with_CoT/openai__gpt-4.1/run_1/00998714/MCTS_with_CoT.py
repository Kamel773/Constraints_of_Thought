import cadquery as cq
import math

# Parameters
side = 0.929516
height = side * math.sqrt(3) / 2
semicircle_d = 0.619677
semicircle_r = semicircle_d / 2
extrude_height = 0.3

# Triangle vertices, pointing downwards (base on top, tip down)
h = height
v0 = (0, -h/3)  # bottom vertex (centered at origin)
# Top left and right vertices
v1 = (-side/2, h*2/3)
v2 = (side/2, h*2/3)

# Start sketching
tw = (
    cq.Workplane("XY")
    .moveTo(*v0)
    .lineTo(*v1)
    .lineTo(*v2)
    .close()
)

# Draw semicircular cutout at the bottom vertex (v0)
tw = (
    tw
    .moveTo(v0[0] - semicircle_r, v0[1])
    .threePointArc((v0[0], v0[1] + semicircle_r), (v0[0] + semicircle_r, v0[1]))
    .close()
)

# Extrude
result = tw.extrude(extrude_height)

# Export
result.val().exportStl("MCTS_with_CoT.stl")