import cadquery as cq
import math

# Parameters
base = 1.19143
height = 0.85714
thickness = 0.085714
fillet_radius = 0.094286
fillet_outer_diameter = 0.214604
hole_diameter = 0.094286

# Triangle vertices (isosceles, base on X axis)
v1 = (-base/2, 0)
v2 = (base/2, 0)
v3 = (0, height)

# Amount to clip off the top vertex (flat)
flat_height = height - 0.07  # flat about 0.07 units below top vertex

# Calculate intersection points of triangle sides with the horizontal flat line
def line_intersection(p1, p2, y):
    # Given a line from p1 to p2 and a horizontal line at y, find intersection
    x1, y1 = p1
    x2, y2 = p2
    if y2 != y1:
        t = (y - y1) / (y2 - y1)
        x = x1 + t * (x2 - x1)
        return (x, y)
    else:
        # Parallel (should not happen in this use)
        return None
flat_y = flat_height
pt1 = line_intersection(v1, v3, flat_y)  # left side
pt2 = line_intersection(v2, v3, flat_y)  # right side

# Sketch the triangle with the top flat
triangle_points = [v1, v2, pt2, pt1]

# Build initial 2D profile
result = (
    cq.Workplane("XY")
      .polyline(triangle_points)
      .close()
)

# Extrude to 3D before using .edges() and .fillet()
result = result.extrude(thickness)

# Fillet the two bottom corners
result = result.edges(
    cq.selectors.NearestToPointSelector((v1[0], v1[1], 0))
).fillet(fillet_radius)
result = result.edges(
    cq.selectors.NearestToPointSelector((v2[0], v2[1], 0))
).fillet(fillet_radius)

# Place holes near each corner. Holes need to be cut on the extruded solid, so we do this after extrusion
hole_offset = 0.15  # Distance inward from each corner for hole
center = ((v1[0] + v2[0] + v3[0])/3, (v1[1] + v2[1] + v3[1])/3)
hole_positions = []
for corner in [v1, v2, pt1]:
    dx = center[0] - corner[0]
    dy = center[1] - corner[1]
    length = math.hypot(dx, dy)
    if length == 0:
        pos = corner
    else:
        pos = (corner[0] + dx/length * hole_offset,
               corner[1] + dy/length * hole_offset)
    hole_positions.append(pos)

for pos in hole_positions:
    result = result.faces(">Z").workplane().center(*pos).hole(hole_diameter)

solid = result

# Cut a rectangular section from the top flat edge
notch_width = 0.25
notch_height = 0.06
notch_depth = 0.07
notch_x = 0
notch_y = flat_y - notch_height/2
solid = solid.faces("<Y").workplane(centerOption="CenterOfMass").center(notch_x, notch_y).rect(notch_width, notch_height).cutBlind(-notch_depth)

# Cut a cylindrical hole near the base center
base_center = (0, 0)
base_hole_offset = 0.18  # distance up from base
base_hole_pos = (0, base_hole_offset)
base_hole_diam = 0.12
solid = solid.faces("<Z").workplane().center(*base_hole_pos).hole(base_hole_diam)

# Final object
default_result = solid

default_result.val().exportStl("MCTS.stl")