import cadquery as cq
import math
import numpy as np
from cadquery import Location, Vector
from cadquery.occ_impl.shapes import Vector as CQVector

# Step 1: Create a cylinder as the base solid for the sliced object
cyl_diameter = 0.375
cyl_radius = cyl_diameter / 2
cyl_height = 0.691189

cylinder = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# Step 2: Define the cutting plane
arc_len = 0.208765
angle = arc_len / cyl_radius  # radians
x1, y1, z1 = cyl_radius, 0, 0
x2 = cyl_radius * math.cos(angle)
y2 = cyl_radius * math.sin(angle)
z2 = cyl_height

import numpy as np
p0 = np.array([x1, y1, z1]) # base perimeter
p1 = np.array([x2, y2, z2]) # top perimeter
p2 = np.array([0, 0, 0])    # base center

# The normal is ( (p1-p0) x (p2-p0) )
v1 = p1 - p0
v2 = p2 - p0
normal = np.cross(v1, v2)
normal = normal / np.linalg.norm(normal)

# Step 3: Use the cutting plane to remove approximately one-third of the cylinder
plane_origin = Vector(x1, y1, z1)
plane_normal = Vector(normal[0], normal[1], normal[2])

# Box size: large enough to cover the cylinder
box_size = max(cyl_diameter, cyl_height) * 3
# Offset the box center along the normal so it's fully past the cylinder
box_center = plane_origin + plane_normal.multiply(box_size/2)

# For xDir, if cross == (0,0,0), pick something perpendicular manually
xdir = plane_normal.cross(Vector(0,0,1))
if xdir.Length < 1e-8:
    xdir = Vector(1,0,0)

cut_box = (
    cq.Workplane(cq.Plane(origin=box_center, 
                          xDir=xdir, 
                          normal=plane_normal))
    .box(box_size, box_size, box_size, centered=(True, True, True))
)

# Subtract the box from the cylinder to slice off the unwanted third (keep larger portion)
sliced = cylinder.cut(cut_box)

# Step 4: Rotate the result for proper orientation
# Let's align the sliced face so it's vertical, i.e., rotate so the plane's normal is along the Y axis

def rotation_between_vectors(v_from, v_to):
    v_from = CQVector(v_from[0], v_from[1], v_from[2])
    v_to = CQVector(v_to[0], v_to[1], v_to[2])
    axis = v_from.cross(v_to)
    if axis.Length == 0:
        # Already aligned or exactly opposite
        if (v_from - v_to).Length < 1e-8:
            return (Vector(0,0,1), 0)
        else:
            # 180 deg, any perpendicular axis
            perp = CQVector(1,0,0) if abs(v_from.z) < 0.99 else CQVector(0,1,0)
            axis = v_from.cross(perp)
            axis = axis.normalized() # <-- FIX: use normalized()
            return (Vector(axis.x, axis.y, axis.z), 180)
    axis = axis.normalized() # <-- FIX: use normalized()
    angle = math.degrees(math.acos(v_from.dot(v_to) / (v_from.Length * v_to.Length)))
    return (Vector(axis.x, axis.y, axis.z), angle)

rot_axis, rot_angle = rotation_between_vectors(normal, [0,1,0])
rotated = sliced.rotate((0,0,0), (rot_axis.x, rot_axis.y, rot_axis.z), rot_angle)

# Step 5: Translate or reposition if necessary (center the solid at the origin)
bbox = rotated.val().BoundingBox()
center_x = (bbox.xmin + bbox.xmax)/2
center_y = (bbox.ymin + bbox.ymax)/2
center_z = (bbox.zmin + bbox.zmax)/2
final_result = rotated.translate((-center_x, -center_y, -center_z))

# Export as STL
final_result.val().exportStl("Const.stl")