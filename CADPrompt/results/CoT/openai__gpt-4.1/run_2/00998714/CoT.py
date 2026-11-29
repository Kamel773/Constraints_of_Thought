import cadquery as cq
import math

# Triangle parameters
side_length = 0.929516
height = math.sqrt(3) / 2 * side_length
extrude_height = 0.3

# Semicircle parameters
diameter = 2/3 * side_length  # ~0.619677
radius = diameter / 2

# Calculate triangle vertices (pointing downwards, centered at origin)
# Place base horizontally at the top, point downwards
p1 = (-side_length/2, height/3)              # Left vertex
p2 = (side_length/2, height/3)               # Right vertex
p3 = (0, -2*height/3)                        # Bottom vertex (downwards)

# Create triangle wire and face
triangle_wire = (
    cq.Workplane("XY")
    .polyline([p1, p2, p3])
    .close()
)
triangle_face = triangle_wire.workplane().close().wire().toPending().close().extrude(0.001).faces('>Z').workplane(offset=0).add(triangle_wire.ctx.pendingWires[-1]).close().faces('>Z').val().shell(0)
# In reality, simply: triangle_face = triangle_wire.close().consolidateWires().wire().toPending().val().face() -- but CQ API: just use .close() then .toPending().

# Actually, typical CQ usage is:
triangle = (
    cq.Workplane("XY")
    .polyline([p1, p2, p3])
    .close()
)

# Semicircle cutout: center at p3 (bottom vertex), flat edge aligned with triangle edge
semicircle = (
    cq.Workplane("XY")
    .moveTo(p3[0] - radius, p3[1])
    .threePointArc((p3[0], p3[1] + radius), (p3[0] + radius, p3[1]))
    .close()
)

# Subtract semicircle from triangle (both are wires)
triangle_cut = triangle.cut(semicircle)

# Extrude to 3D
solid = triangle_cut.extrude(extrude_height)

# Export STL
solid.val().exportStl("CoT.stl")
