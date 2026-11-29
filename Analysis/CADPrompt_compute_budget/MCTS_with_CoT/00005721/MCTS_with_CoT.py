import cadquery as cq
import math

# Parameters
base = 1.5
height = 0.73113
thickness = 0.00472

# Construct an obtuse scalene triangle
# Let A(-a/2, 0), B(a/2, 0) define the base
# Choose C(xc, yc) above base, so that angle at C is obtuse and triangle is scalene
# Let's use the Law of Cosines to get a point C so that angle C is obtuse

# Place base on X axis, centered
xA, yA = -base/2, 0
xB, yB = base/2, 0

# To ensure obtuse at C, set C above center, off to one side
# Place C at a fraction to the left of center, at full height
frac = 0.25
xC = (1 - 2*frac)*base/2  # shift left from center
yC = height

# Vertices
pts = [(xA, yA), (xB, yB), (xC, yC)]

# Center the triangle at its centroid
cx = (xA + xB + xC)/3
cy = (yA + yB + yC)/3
pts_centered = [(x - cx, y - cy) for (x, y) in pts]

# Make 2D triangle
tri = cq.Workplane("XY").polyline(pts_centered).close()

# Extrude symmetrically about XY plane
solid = tri.extrude(thickness/2, both=True)

# Calculate angles to find obtuse angle location
import numpy as np
def angle_between(a, b, c):
    # angle at point b, between a and c
    ba = np.array([a[0]-b[0], a[1]-b[1]])
    bc = np.array([c[0]-b[0], c[1]-b[1]])
    cos_theta = np.dot(ba, bc)/(np.linalg.norm(ba)*np.linalg.norm(bc))
    return np.arccos(np.clip(cos_theta, -1, 1))
angles = [
    angle_between(pts_centered[2], pts_centered[0], pts_centered[1]), # at A
    angle_between(pts_centered[0], pts_centered[1], pts_centered[2]), # at B
    angle_between(pts_centered[1], pts_centered[2], pts_centered[0])  # at C
]
obtuse_idx = int(np.argmax(angles))
obtuse_pt = pts_centered[obtuse_idx]

# Rotate so that obtuse angle points along +Y
obtuse_vec = np.array([obtuse_pt[0], obtuse_pt[1]])
angle_to_y = math.atan2(obtuse_vec[0], obtuse_vec[1])  # angle from obtuse_pt vector to +Y
angle_deg = -math.degrees(angle_to_y)  # negative to rotate obtuse_vec to +Y
solid = solid.rotate((0, 0, 0), (0, 0, 1), angle_deg)

# Ensure centroid at origin (should already be, but recenter just in case)
solid = solid.translate(tuple(-np.mean(np.array(pts_centered), axis=0)) + (0,))

solid.val().exportStl("MCTS_with_CoT.stl")