import cadquery as cq
import math

# Step 1: Create the base cylinder
diameter = 0.375
radius = diameter / 2
height = 0.691189
cylinder = cq.Workplane("XY").circle(radius).extrude(height)

# Step 2: Define the slicing wedge
# The cutting plane starts at one point at the base, extends up to a point 0.208765 units along the top, then angles back down to the opposite side at the base.
# Let's define:
# - base p0: at angle 0 deg on base (x0, y0, 0)
# - top p1: at angle a on top circle (x1, y1, height), where a is such that arc length along top = 0.208765
# - base p2: at angle 180 deg on base (opposite of p0)

# Calculate angle for arc length 0.208765 at top
arc_length = 0.208765
angle = arc_length / radius  # in radians

# Points on base and top circles
p0 = (radius, 0, 0)
p1 = (radius * math.cos(angle), radius * math.sin(angle), height)
p2 = (-radius, 0, 0)

# For the wedge, we need a large enough box to cut away the unwanted portion
# We'll make a wedge-like block that covers the region to be removed

# Create the vertices of the cutting block (extrude through the cylinder)
block_length = diameter * 2
block_width = diameter * 2
block_height = height * 2

# Position the block so that its face matches the cutting plane defined by p0, p1, and p2
# We'll create a large block and use CQ's "split" to slice the cylinder

# First, get three points on the plane
plane_p0 = cq.Vector(*p0)
plane_p1 = cq.Vector(*p1)
plane_p2 = cq.Vector(*p2)

# The normal of the cutting plane
v1 = plane_p1 - plane_p0
v2 = plane_p2 - plane_p0
normal = v1.cross(v2).normalized()

# Center point on the plane for the block
center_on_plane = (plane_p0 + plane_p1 + plane_p2) / 3

# Create a large box (the cutting block)
block = (
    cq.Workplane("XY")
    .box(block_length, block_width, block_height, centered=(True, True, True))
    .translate((0, 0, height / 2))
)

# Move block center to center_on_plane
block = block.translate(center_on_plane.toTuple())

# Find rotation required to align block's XY plane to the cutting plane
# The default box has normal (0,0,1); rotate to align to cutting plane normal
z_dir = cq.Vector(0, 0, 1)
rot_axis = z_dir.cross(normal)
rot_angle = math.degrees(z_dir.getAngle(normal))
if rot_axis.Length > 1e-6:
    block = block.rotate((0, 0, 0), rot_axis.toTuple(), rot_angle)

# Step 2: Cut away the wedge from the cylinder
cylinder_sliced = cylinder.cut(block)

# Step 3: Rotate so sliced face is parallel to XZ (i.e., flat face aligned vertically)
# The sliced face's normal is 'normal'. We want to rotate so that 'normal' aligns with (0,1,0) (the Y axis)
# Find rotation axis and angle
final_normal = cq.Vector(0, 1, 0)
rot_axis2 = normal.cross(final_normal)
rot_angle2 = math.degrees(normal.getAngle(final_normal))
if rot_axis2.Length > 1e-6:
    cylinder_sliced = cylinder_sliced.rotate((0, 0, 0), rot_axis2.toTuple(), rot_angle2)

# Export as STL
cylinder_sliced.val().exportStl("MCTS_with_CoT.stl")