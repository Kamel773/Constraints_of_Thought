import cadquery as cq
import math

# Parameters
base_length = 1.19143
height = 0.85714
triangle_thickness = 0.085714
corner_radius = 0.094286
corner_outer_diameter = 0.214604
hole_diameter = 0.094286

# Triangle vertices (isosceles, base at y=0, center at x=0)
half_base = base_length / 2
v1 = (-half_base, 0)
v2 = (half_base, 0)
v3 = (0, height)

# Flat top edge offset from tip
flat_offset = 0.06  # adjust as needed for a small flat
triangle_tip_y = height
flat_y = triangle_tip_y - flat_offset
# Find the intersection points of y=flat_y with the triangle arms
# Slope of side from v1 to v3: (height - 0)/(0 - (-half_base)) = height/half_base
x_flat = flat_y * half_base / height
flat_left = (-x_flat, flat_y)
flat_right = (x_flat, flat_y)

# Make triangle profile with flat top
triangle_pts = [v1, v2, flat_right, flat_left]

# Start sketch
sk = cq.Sketch().polygon(triangle_pts)

# Fillet the two bottom corners
# Sketch.fillet(distance, indices) only takes two arguments: the radius and a list of indices
sk = sk.fillet(corner_outer_diameter/2, [0, 1])  # CORRECTED: Only two arguments are given (radius, indices)

# Add holes near each triangle corner (position by offsetting inward)
hole_offset = 0.12  # small offset from each vertex
holes = []
# For base corners
for vx in [v1, v2]:
    # Direction: along the angle bisector, which for base vertex is straight up (y direction)
    hx = vx[0]
    hy = vx[1] + hole_offset
    holes.append((hx, hy))
# For top (flat) edge, put hole in center of flat edge, offset down slightly
flat_center_x = (flat_left[0] + flat_right[0]) / 2
flat_center_y = flat_left[1] - hole_offset
holes.append((flat_center_x, flat_center_y))

for hx, hy in holes:
    sk = sk.vertices([(hx, hy)]).circle(hole_diameter/2)

# Extrude
solid = sk.extrude(triangle_thickness)

# Cut rectangular section from top edge (centered, width 0.3, height 0.08)
rect_width = 0.3
rect_height = 0.08
rect_x = 0
rect_y = flat_y + rect_height/2 - 0.02  # slightly below flat edge
solid = solid.faces('>Z').workplane().center(rect_x, rect_y).rect(rect_width, rect_height).cutThruAll()

# Cut cylindrical hole near base center (centered horizontally, offset from base edge)
base_hole_offset = 0.17
base_hole_center = (0, base_hole_offset)
solid = solid.faces('>Z').workplane().center(*base_hole_center).hole(hole_diameter)

# Rotate and translate as needed (example: rotate 90 deg about X, move up)
solid = solid.rotate((0,0,0), (1,0,0), 90).translate((0, 0, triangle_thickness/2))

# Export as STL
solid.val().exportStl('CoT.stl')
