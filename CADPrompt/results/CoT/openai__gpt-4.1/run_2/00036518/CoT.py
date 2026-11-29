import cadquery as cq
import math
import numpy as np

# Cylinder parameters
diameter = 0.375
radius = diameter / 2
height = 0.691189

# Define the length along the top edge for slice
slice_top_length = 0.208765

# Create base cylinder
cyl = cq.Workplane("XY").circle(radius).extrude(height)

# The angle on the top corresponding to the chord of slice_top_length
# chord length = 2*R*sin(angle/2) => angle = 2*arcsin(chord/(2R))
theta = 2 * math.asin(slice_top_length / (2 * radius))

# Points on base (z=0)
p1 = (radius, 0, 0)
p3 = (radius * math.cos(math.pi), radius * math.sin(math.pi), 0)

# Points on top (z=height)
p2 = (radius * math.cos(theta/2), radius * math.sin(theta/2), height)
p4 = (radius * math.cos(-theta/2), radius * math.sin(-theta/2), height)

# Find the midpoint and normal for the cutting plane
def vec(a, b):
    return np.array(b) - np.array(a)

normal_np = np.cross(vec(p1, p2), vec(p1, p3))
normal_np = normal_np / np.linalg.norm(normal_np)
normal = tuple(float(x) for x in normal_np)  # Convert to tuple of floats

# Get a point on the plane
plane_point = p1

# For CadQuery, define a plane using origin and normal
box_size = diameter * 2

# Build the cutting tool
cut_box = (
    cq.Workplane(cq.Plane(origin=plane_point, normal=normal))
    .box(box_size, box_size, box_size, centered=(True, True, False))
    .translate((0, 0, -box_size/2))
)

# Cut the cylinder with the box to remove about one third
result = cyl.cut(cut_box)

# Export to STL
result.val().exportStl("CoT.stl")
