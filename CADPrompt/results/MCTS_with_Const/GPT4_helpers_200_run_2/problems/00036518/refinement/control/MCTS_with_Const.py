import cadquery as cq
import math

# Parameters
cyl_diam = 0.375
cyl_radius = cyl_diam / 2
cyl_height = 0.691189
slice_top_len = 0.208765

# Full cylinder
cyl = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# Calculate angle representing the arc at the top
circumference = math.pi * cyl_diam
arc_theta = slice_top_len / circumference * 2 * math.pi  # radians
arc_deg = math.degrees(arc_theta)

# Build the slicing wedge as a large prism that will cut away ~1/3 of cylinder
extend = 0.2  # Extra to ensure full cut
# Base points (on XY plane, z=0)
p0 = (cyl_radius + extend, 0, 0)
p1 = (-cyl_radius - extend, 0, 0)
# Top points (on XY plane at z=height), offset around the circle by arc_theta
x2 = (cyl_radius + extend) * math.cos(arc_theta)
y2 = (cyl_radius + extend) * math.sin(arc_theta)
x3 = (-cyl_radius - extend) * math.cos(arc_theta)
y3 = (-cyl_radius - extend) * math.sin(arc_theta)
p2 = (x2, y2, cyl_height)
p3 = (x3, y3, cyl_height)
# Make the wedge
wedge = cq.Workplane("XY").polyline([p0[:2], p1[:2], (x3, y3), (x2, y2)]).close().extrude(cyl_height)

# The wedge sits such that the 'slice' is at arc_theta from the Y axis; align to cylinder center
# No rotation needed, as constructed in correct place

# Cut the wedge from the cylinder to produce the sliced cylinder
result = cyl.cut(wedge)

# Optionally, re-orient if needed (the cut is vertical and matches the spec)

# Export
result.val().exportStl("MCTS_with_Const.stl")
