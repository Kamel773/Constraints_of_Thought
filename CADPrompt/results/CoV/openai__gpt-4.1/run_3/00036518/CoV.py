import cadquery as cq
import math

cyl_d = 0.375
cyl_h = 0.691189
top_chord = 0.208765
r = cyl_d / 2

# Angle subtended by top chord
theta = 2 * math.asin(top_chord / (2 * r))
# Midpoint of top chord
x_chord = r * math.cos(theta / 2)
y_chord = r * math.sin(theta / 2)

# Cutting plane: passes through (x=-r, y=0, z=0) and (x_chord, y_chord, z=cyl_h)
# Find plane normal by cross product
p0 = (-r, 0, 0)
p1 = (x_chord, y_chord, cyl_h)
p2 = (r, 0, 0)
v1 = (p1[0]-p0[0], p1[1]-p0[1], p1[2]-p0[2])
v2 = (p2[0]-p0[0], p2[1]-p0[1], p2[2]-p0[2])
nx = v1[1]*v2[2] - v1[2]*v2[1]
ny = v1[2]*v2[0] - v1[0]*v2[2]
nz = v1[0]*v2[1] - v1[1]*v2[0]
norm = math.sqrt(nx**2 + ny**2 + nz**2)
plane_normal = (nx/norm, ny/norm, nz/norm)
plane_origin = p0

# Build cylinder
cyl = cq.Workplane('XY').circle(r).extrude(cyl_h)

# Cut with plane using Workplane.split
split_wp = cyl.split(plane_origin=plane_origin, plane_normal=plane_normal, keepBottom=True)

# Export result
split_wp.val().exportStl('CoV.stl')