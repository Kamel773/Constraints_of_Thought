import cadquery as cq
import math

diameter = 0.375
radius = diameter / 2
height = 0.691189
cut_length_top = 0.208765
theta = cut_length_top / radius
A = (radius, 0, 0)
B = (
    radius * math.cos(theta),
    radius * math.sin(theta),
    height
)
C = (-radius, 0, 0)

v1 = (
    B[0] - A[0],
    B[1] - A[1],
    B[2] - A[2]
)
v2 = (
    C[0] - A[0],
    C[1] - A[1],
    C[2] - A[2]
)
n = (
    v1[1]*v2[2] - v1[2]*v2[1],
    v1[2]*v2[0] - v1[0]*v2[2],
    v1[0]*v2[1] - v1[1]*v2[0]
)
d = -(n[0]*A[0] + n[1]*A[1] + n[2]*A[2])
plane = (n[0], n[1], n[2], d)

def split_obj(obj, plane):
    nx, ny, nz, d = plane
    norm = (nx**2 + ny**2 + nz**2)**0.5
    nx, ny, nz = nx/norm, ny/norm, nz/norm
    # The correct argument names are 'point' and 'normal' for cadquery's split
    return obj.split(point=A, normal=(nx, ny, nz), keepTop=True)

result = split_obj(cq.Workplane('XY').circle(radius).extrude(height), plane)
result.val().exportStl('CTP.stl')