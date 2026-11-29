import cadquery as cq
import math

# Parameters
t_base = 1.19143            # base length of triangle
height = 0.85714            # height of triangle
corner_radius = 0.094286    # inner radius for bottom corner rounding
outer_diameter = 0.214604   # outer diameter for rounding (unused in direct CQ ops but included for reference)
hole_diameter = 0.094286    # diameter of corner holes
thickness = 0.085714        # extrusion height
flat_edge_height = 0.85714  # height from base to cut top

# Triangle vertices (isosceles, base on X axis, centered at origin)
p1 = (-t_base/2, 0)                    # left base vertex
p2 = ( t_base/2, 0)                    # right base vertex
p3 = (0, height)                       # top vertex

# Amount to cut off the top for flat edge (distance from top along Y)
# Let's choose a flat length of 0.2 units for the flat edge (adjustable)
flat_length = 0.2
# Find the two points on the triangle sides at y = height - flat_length / 2
flat_y = height - flat_length / 2
# Equation of left side: from p1 to p3
# y = m1*x + c1; m1 = (height-0)/(0 - (-t_base/2)) = height/(t_base/2)
m1 = height/(t_base/2)
# x = (y - c1)/m1; c1 = 0
x_left = (flat_y) / m1 + p1[0]
# Equation of right side: from p2 to p3
m2 = height/(-t_base/2)
x_right = (flat_y) / m2 + p2[0]

# Create triangle sketch with top flat
tri_pts = [p1, p2, (x_right, flat_y), (x_left, flat_y)]

# --- THE CORRECTION: Use Workplane for 2D construction/extrude ---
# Start the 2D workplane (instead of .Sketch)
wp = (
    cq.Workplane("XY")
    .polyline(tri_pts)
    .close()
)

# Round bottom corners (p1 and p2)
# Vertices 0 (p1) and 1 (p2) are the bottom corners
wp = wp.vertices([0, 1]).fillet(corner_radius)

# Add corner holes
# Bottom left
wp = wp.pushPoints([p1]).hole(hole_diameter)
# Bottom right
wp = wp.pushPoints([p2]).hole(hole_diameter)
# Top (flat edge left and right)
wp = wp.pushPoints([(x_right, flat_y), (x_left, flat_y)]).hole(hole_diameter)

# Extrude to thickness
part = wp.extrude(thickness)

# Cut a rectangular section from the top flat edge
# Rectangle width: let's take 40% of base, height: 0.12 units
rect_width = t_base * 0.4
rect_height = 0.12
rect_center_y = flat_y + rect_height/2 - 0.01
part = part.cut(
    cq.Workplane("XY")
    .center(0, rect_center_y)
    .rect(rect_width, rect_height)
    .extrude(thickness * 2)
)

# Cut a cylindrical hole near the base center
hole_offset_y = 0.13
hole_radius = hole_diameter/2
part = part.cut(
    cq.Workplane("XY")
    .center(0, hole_offset_y)
    .circle(hole_radius)
    .extrude(thickness * 2)
)

# Final orientation (example: rotate so base is on XY, then translate)
final = part.rotate((0,0,0),(1,0,0),0).translate((0,0,0))

# Export as STL
final.val().exportStl("CoT_RS.stl")
