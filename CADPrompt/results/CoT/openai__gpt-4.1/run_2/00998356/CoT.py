import cadquery as cq
import math

# Triangle dimensions
base = 1.19143
height = 0.85714
thickness = 0.085714

# Rounding parameters
corner_radius = 0.094286
outer_diameter = 0.214604

# Hole parameters
corner_hole_diam = 0.094286

# Top cut (flat)
top_flat_height = 0.85714  # from base
flat_offset = 0.05  # distance below top for the flat, adjust as needed

# Triangle vertices (isosceles, base on X axis, centered at origin)
v1 = (-base / 2, 0)
v2 = (base / 2, 0)
v3 = (0, height)

# Calculate the top cut line (flat)
flat_y = top_flat_height - flat_offset
# Find intersection points of triangle sides with this y position
def x_on_side(y, p1, p2):
    # Linear interpolation to find x at given y
    (x1, y1), (x2, y2) = p1, p2
    if y2 == y1:
        return x1
    t = (y - y1) / (y2 - y1)
    return x1 + t * (x2 - x1)

x_left = x_on_side(flat_y, v1, v3)
x_right = x_on_side(flat_y, v2, v3)

# Build triangle outline with rounded bottom corners and top flat
top_flat_p1 = (x_left, flat_y)
top_flat_p2 = (x_right, flat_y)

# Start sketch
triangle = (
    cq.Workplane("XY")
    # Move to left base corner
    .moveTo(v1[0], v1[1])
    # Draw arc for left corner round
    .radiusArc((v1[0] + corner_radius, v1[1] + corner_radius), corner_radius)
    # Line to left of top flat
    .lineTo(top_flat_p1[0], top_flat_p1[1])
    # Line to right of top flat
    .lineTo(top_flat_p2[0], top_flat_p2[1])
    # Line to right base (top flat to right corner, skipping apex)
    .lineTo(v2[0] - corner_radius, v2[1] + corner_radius)
    # Arc for right corner round
    .radiusArc((v2[0], v2[1]), corner_radius)
    # Close back to left base
    .close()
)

# Extrude triangle
solid = triangle.extrude(thickness)

# Add outer fillets on the two base corners
# Correct usage: NearestToPointSelector(point, search_radius) -- search_radius is positional, not keyword!
# So: NearestToPointSelector(point, 1e-6)
solid = solid.edges(
    cq.selectors.NearestToPointSelector((v1[0], v1[1], 0), 1e-6) |
    cq.selectors.NearestToPointSelector((v2[0], v2[1], 0), 1e-6)
).fillet(outer_diameter/2)

# Add holes near each corner
hole_offset = 0.12  # distance inward from each corner, adjust as needed
# Left base hole
left_hole = (v1[0] + hole_offset, v1[1] + hole_offset)
# Right base hole
right_hole = (v2[0] - hole_offset, v2[1] + hole_offset)
# Top flat hole (centered between x_left and x_right, just below flat)
top_hole = ((x_left + x_right)/2, flat_y - hole_offset)

for loc in [left_hole, right_hole, top_hole]:
    solid = solid.faces("<Z").workplane(centerOption="CenterOfMass").moveTo(loc[0], loc[1]).hole(corner_hole_diam)

# Cut a rectangular section from top flat edge
# Rectangle positioned at the center of the flat, width less than flat width
rect_width = (x_right - x_left) * 0.4
rect_height = 0.1  # depth from flat edge downward
rect_center_x = (x_left + x_right) / 2
rect_y = flat_y - rect_height / 2
solid = solid.faces("<Z").workplane(centerOption="CenterOfMass").center(rect_center_x, rect_y).rect(rect_width, rect_height).cutThruAll()

# Cut a cylindrical hole near the base center
base_center_x = 0
base_center_y = v1[1] + 0.15  # slightly above base
solid = solid.faces("<Z").workplane(centerOption="CenterOfMass").center(base_center_x, base_center_y).hole(0.12)

# Export
solid.val().exportStl("CoT.stl")
