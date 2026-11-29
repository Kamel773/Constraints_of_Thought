import cadquery as cq

# Parameters
base = 1.19143
height = 0.85714
thickness = 0.085714
bottom_fillet_radius = 0.094286
bottom_fillet_outer_diameter = 0.214604
corner_hole_diameter = 0.094286

# Triangle vertices (isosceles triangle, centered at origin)
half_base = base / 2.0
triangle_pts = [
    (-half_base, 0),             # Left base vertex
    (half_base, 0),              # Right base vertex
    (0, height)                  # Top vertex
]

# Cut off the top corner by moving the top vertex downward to create a flat edge
# Flat offset at the top
flat_offset = 0.07  # amount to cut off from the top, adjust as needed
flat_y = height - flat_offset

# Calculate intersection points for flat cut WITHOUT shapely (explicitly)
def segment_line_intersection(p1, p2, y):
    # Find intersection with horizontal y=const
    (x1, y1), (x2, y2) = p1, p2
    if y2 == y1:
        return None  # parallel
    x = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
    return (x, y)

inter_left = segment_line_intersection(triangle_pts[0], triangle_pts[2], flat_y)
inter_right = segment_line_intersection(triangle_pts[1], triangle_pts[2], flat_y)

# Build the polygon with flat top
polygon_pts = [
    triangle_pts[0],
    triangle_pts[1],
    inter_right,
    inter_left
]

# 2D Workplane for sketch
result = (
    cq.Workplane("XY")
    .polyline(polygon_pts)
    .close()
    .extrude(thickness)  # <-- Extrude BEFORE filleting!
)

# Fillet the two bottom corners
# fillet() expects only the radius as argument, and fillets ALL corners
result = result.edges().fillet(bottom_fillet_radius)

# Add corner holes near each corner
hole_offset = 0.15  # distance from each corner along side, adjust as needed
holes = []
# Left base corner
holes.append((triangle_pts[0][0] + hole_offset, triangle_pts[0][1] + hole_offset))
# Right base corner
holes.append((triangle_pts[1][0] - hole_offset, triangle_pts[1][1] + hole_offset))
# Top (now flat) edge: place hole at midpoint of flat edge
flat_mid_x = (inter_left[0] + inter_right[0]) / 2
holes.append((flat_mid_x, flat_y - hole_offset/2))

for hx, hy in holes:
    result = result.faces("<Z").workplane().center(hx, hy).hole(corner_hole_diameter)

# Cut a rectangular section from the top flat edge
# Let's cut a notch at the flat edge, centered horizontally
top_notch_width = 0.25
notch_height = 0.09
notch = (
    cq.Workplane("XY")
    .center(flat_mid_x, flat_y - notch_height / 2)
    .rect(top_notch_width, notch_height)
    .extrude(thickness * 2, both=True)
)
result = result.cut(notch)

# Cut a cylindrical hole near the base center
base_hole_diameter = 0.12
base_hole_offset = 0.13  # upward from base
global_base_center = (0, base_hole_offset)
result = result.faces("<Z").workplane().center(*global_base_center).hole(base_hole_diameter)

# Final orientation (e.g., rotate and translate as needed)
result = result.rotate((0,0,0), (1,0,0), 0).translate((0,0,0))

# Export as STL
result.val().exportStl("MCTS.stl")