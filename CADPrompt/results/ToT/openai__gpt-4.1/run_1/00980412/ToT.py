import cadquery as cq

# Parameters
base = 0.037173
height = 0.759401
thickness = 0.015931
wall = 0.01  # rack wall thickness (adjust as needed, must be less than half base & height)

# Outer triangle points (right-angle at (0,0))
p0 = (0, 0)
p1 = (base, 0)
p2 = (0, height)

# Inner triangle points (offset inwards by wall thickness)
def offset_point(p, direction, distance):
    # Offset a point p in the direction (dx, dy) by distance
    import numpy as np
    v = np.array(direction)
    v = v / np.linalg.norm(v)
    return (p[0] + v[0]*distance, p[1] + v[1]*distance)

import numpy as np
# Directions for offsetting each edge
# For a right triangle at (0,0), (base,0), (0,height):
# Edge 0: p0->p1 (along +X)
# Edge 1: p1->p2 (diag up left)
# Edge 2: p2->p0 (along -Y)

# Normals (inward)
n0 = (0, 1)  # to +Y
n1 = (1/np.sqrt(2), 1/np.sqrt(2))  # inward, bisecting the angle
n2 = (1, 0)  # to +X

# Offset each corner along the bisector of the two adjacent edge normals
# For right triangle, bisectors are:
def bisector(nA, nB):
    v = np.array(nA) + np.array(nB)
    v = v / np.linalg.norm(v)
    return (v[0], v[1])

# At p0 (0,0): normals n2 and n0
b0 = bisector(n2, n0)
# At p1 (base,0): normals n0 and n1
b1 = bisector(n0, n1)
# At p2 (0,height): normals n1 and n2
b2 = bisector(n1, n2)

ip0 = offset_point(p0, b0, wall)
ip1 = offset_point(p1, b1, wall)
ip2 = offset_point(p2, b2, wall)

# Build sketches
result = (
    cq.Workplane('XY')
    .polyline([p0, p1, p2, p0])
    .close()
    .polyline([ip0, ip1, ip2, ip0])
    .close()
    .extrude(thickness)
)

# Export STL
result.val().exportStl("ToT.stl")