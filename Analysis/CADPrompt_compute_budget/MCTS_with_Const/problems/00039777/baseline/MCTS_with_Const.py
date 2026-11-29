import cadquery as cq
import math

# Dimensions
height = 0.103604
length = 0.725228
quarter = length / 4
half = length / 2
mid_offset = 0.0155

# Key points
p0 = (0, 0)
p1 = (length, 0)
p2 = (0.932436, quarter + mid_offset)
p3 = (1.05676, half)
p4 = (0.932436, length - (quarter + mid_offset))
p5 = (length, length)
p6 = (0, length)

# Find midpoints for the top two edges (p2-p3 and p3-p4)
def near_midpoint(a, b, eps=1e-3):
    # Slight offset to create an obtuse angle close to 180deg
    mx = (a[0] + b[0]) / 2
    my = (a[1] + b[1]) / 2
    # Offset perpendicular to the edge, very small
    dx = b[0] - a[0]
    dy = b[1] - a[1]
    norm = math.hypot(dx, dy)
    if norm == 0:
        return (mx, my)
    perp_x = -dy / norm
    perp_y = dx / norm
    return (mx + eps * perp_x, my + eps * perp_y)

# Break p2-p3 and p3-p4 each into two segments at a near-midpoint with a slight offset
mp23 = near_midpoint(p2, p3, eps=1e-3)
mp34 = near_midpoint(p3, p4, eps=1e-3)

# Ordered points
points = [
    p0, p1, p2, mp23, p3, mp34, p4, p5, p6, p0
]

# Create the 2D profile
wp = cq.Workplane("XY")
wp = wp.polyline(points)
wp = wp.close()

# Extrude
solid = wp.extrude(height)

# Orient the object (translate so that lowest Z is at 0, and center in XY)
bbox = solid.val().BoundingBox()
trans_x = - (bbox.xmax + bbox.xmin) / 2
trans_y = - (bbox.ymax + bbox.ymin) / 2
trans_z = -bbox.zmin
result = solid.translate((trans_x, trans_y, trans_z))

result.val().exportStl("MCTS_with_Const.stl")