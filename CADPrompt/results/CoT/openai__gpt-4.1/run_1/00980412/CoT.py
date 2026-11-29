import cadquery as cq

# Parameters
t_base = 0.037173  # base length
h_tri = 0.759401   # height
thickness = 0.015931  # extrusion thickness
rack_width = 0.02      # rack frame width (arbitrary, less than half base)

# Outer right-angled triangle points (right angle at origin)
outer_pts = [
    (0, 0),
    (t_base, 0),
    (0, h_tri),
    (0, 0)
]

# Inner (offset) triangle (inward offset by rack_width)
# For a right triangle at (0,0), the offset triangle points can be found by moving each side inwards
# Compute the inner triangle points manually
import numpy as np
def offset_point(p1, p2, offset):
    # From p1 to p2, compute a vector perpendicular to the segment (to the left when looking from p1 to p2)
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    length = (dx**2 + dy**2)**0.5
    # Perpendicular vector (normalized)
    perp = (-dy/length, dx/length)
    # Offset p1 and p2
    return (p1[0] + perp[0]*offset, p1[1] + perp[1]*offset), (p2[0] + perp[0]*offset, p2[1] + perp[1]*offset)

# Offset each edge and find intersection points for inner triangle
A = np.array([0,0])
B = np.array([t_base,0])
C = np.array([0,h_tri])

def line(p, q):
    # Returns line in Ax + By + C = 0 form
    a = q[1] - p[1]
    b = p[0] - q[0]
    c = q[0]*p[1] - p[0]*q[1]
    return a, b, c

def offset_line(p, q, offset):
    # Offset a line by 'offset' in direction of the left normal
    a, b, c = line(p, q)
    length = (a**2 + b**2)**0.5
    c_new = c + offset*length
    return a, b, c_new

def intersect(l1, l2):
    # Intersect two lines given as (a,b,c)
    a1,b1,c1 = l1
    a2,b2,c2 = l2
    d = a1*b2 - a2*b1
    if abs(d) < 1e-9:
        return None
    x = (b1*c2 - b2*c1)/d
    y = (a2*c1 - a1*c2)/d
    return (x, y)

# Sides: AB, BC, CA
# Offset each by rack_width
l_AB = offset_line(A, B, rack_width)
l_BC = offset_line(B, C, rack_width)
l_CA = offset_line(C, A, rack_width)

# Inner triangle vertices: intersection of offset lines
A1 = intersect(l_CA, l_AB)
B1 = intersect(l_AB, l_BC)
C1 = intersect(l_BC, l_CA)

inner_pts = [A1, B1, C1, A1]

# Create the sketch
result = (
    cq.Workplane("XY")
    .polyline(outer_pts)
    .close()
    .polyline(inner_pts)
    .close()
    .extrude(thickness)
)

# Export as STL
result.val().exportStl("CoT.stl")