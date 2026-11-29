import cadquery as cq
import math
# Dimensions
cyl_diam = 0.375
cyl_radius = cyl_diam / 2
cyl_height = 0.691189
slice_top_len = 0.208765
# Build cylinder
cyl = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)
# Find angle on cylinder top corresponding to slice_top_len
circumference = math.pi * cyl_diam
arc_theta = slice_top_len / circumference * 2 * math.pi  # radians
# Define three points of the cutting plane:
# 1. (x1, y1, z1): base at angle 0
# 2. (x2, y2, z2): top at angle arc_theta
# 3. (x3, y3, z3): base at angle arc_theta
x1, y1, z1 = cyl_radius, 0, 0
x2 = cyl_radius * math.cos(arc_theta)
y2 = cyl_radius * math.sin(arc_theta)
z2 = cyl_height
x3, y3, z3 = x2, y2, 0
# Create a large box to use as a cutting tool for the angled slice
# The box will be positioned and rotated so that one face passes through points (x1, y1, z1) and (x2, y2, z2)
# We'll calculate the midpoint and normal vector for the plane
# Vector from base to top cut point
vx = x2 - x1
vy = y2 - y1
vz = z2 - z1
# Plane normal (cross product of vectors along base arc and up the side)
# Use base arc vector: from (x1, y1, z1) to (x3, y3, z3)
base_arc_v = (x3 - x1, y3 - y1, z3 - z1)
up_v = (x2 - x1, y2 - y1, z2 - z1)
nx = base_arc_v[1]*up_v[2] - base_arc_v[2]*up_v[1]
ny = base_arc_v[2]*up_v[0] - base_arc_v[0]*up_v[2]
nz = base_arc_v[0]*up_v[1] - base_arc_v[1]*up_v[0]
# Normalize normal
length = math.sqrt(nx*nx + ny*ny + nz*nz)
if length == 0:
    nx, ny, nz = 0, 0, 1  # fallback to vertical
else:
    nx, ny, nz = nx/length, ny/length, nz/length
# The plane passes through (x1, y1, z1), has normal (nx, ny, nz)
# Make an oversized box (the cutter) and orient it so one face is the cutting plane
box_size = cyl_diam * 2
box_height = cyl_height * 2
cutter = cq.Workplane("XY").box(box_size, box_size, box_height, centered=(True, True, True))
# Move box so that its bottom face is at the origin, then move to (x1, y1, z1)
cutter = cutter.translate((0, 0, box_height/2))
cutter = cutter.translate((x1, y1, z1))
# Align box so its -Z face is the cutting plane
# Construct rotation axis and angle: rotate box so its local Z axis aligns with the normal
# Use Rodrigues' rotation formula
import numpy as np
z_axis = np.array([0,0,1])
normal = np.array([nx, ny, nz])
v = np.cross(z_axis, normal)
s = np.linalg.norm(v)
c = np.dot(z_axis, normal)
if s == 0:
    # Aligned, no rotation needed
    cutter_aligned = cutter
else:
    vx, vy, vz = v/s
    angle_deg = math.degrees(math.acos(c))
    cutter_aligned = cutter.rotate((0,0,0), (vx, vy, vz), angle_deg)
# Now subtract this cutter from the cylinder
result = cyl.cut(cutter_aligned)
# Orient so base is at z=0
result = result.translate((0,0,0))
result.val().exportStl("MCTS_with_Const.stl")
