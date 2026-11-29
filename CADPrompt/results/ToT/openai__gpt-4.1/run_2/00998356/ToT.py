import cadquery as cq
import math

# Parameters
base_length = 1.19143
height = 0.85714
corner_radius = 0.094286
corner_outer_diam = 0.214604
corner_outer_radius = corner_outer_diam / 2
hole_diameter = 0.094286
extrude_height = 0.085714

def isosceles_triangle_points(base, height):
    # Bottom left
    p1 = (0, 0)
    # Bottom right
    p2 = (base, 0)
    # Top vertex
    p3 = (base/2, height)
    return [p1, p2, p3]

# Triangle points
pts = isosceles_triangle_points(base_length, height)

# Calculate vectors for bottom sides
v_left = (pts[2][0] - pts[0][0], pts[2][1] - pts[0][1])
v_right = (pts[2][0] - pts[1][0], pts[2][1] - pts[1][1])

# Flat the top by cutting off the top vertex
flat_top_height = height - 0.085714  # flat cut: 0.085714 from very top
flat_top_y = flat_top_height

# Build main triangle
tri = (
    cq.Workplane("XY")
    .polyline([pts[0], pts[1], pts[2], pts[0]])
    .close()
)

# Round (fillet) bottom two corners by making a wire with arcs
# We will approximate by removing sharp corners with fillet after extruding

# Extrude the triangle
tri3d = tri.extrude(extrude_height)

# Fillet the two bottom corners
tri3d = tri3d.edges("|Z and (<<Y or >>Y)").fillet(corner_radius)

# Flat the top by cutting with a box
flat_cut = (
    cq.Workplane("XY")
    .rect(base_length, 2)
    .extrude(extrude_height)
    .translate((base_length/2, flat_top_y + 1, 0))
)
tri3d = tri3d.cut(flat_cut)

# Add holes near each corner
hole_offset = 0.14  # distance from each corner along each edge
hole_radius = hole_diameter / 2
# Bottom left
hole1_center = (pts[0][0] + hole_offset, pts[0][1] + hole_offset)
# Bottom right
hole2_center = (pts[1][0] - hole_offset, pts[1][1] + hole_offset)
# Top (flat now)
hole3_center = (pts[2][0], flat_top_y - 0.11)

for pt in [hole1_center, hole2_center, hole3_center]:
    tri3d = tri3d.faces('>Z').workplane().pushPoints([pt]).hole(hole_diameter)

# Cut a rectangular section from the top flat edge
rect_cut_width = 0.25
rect_cut_height = 0.13
rect_cut = (
    cq.Workplane("XY")
    .rect(rect_cut_width, rect_cut_height)
    .extrude(extrude_height * 2)
    .translate((base_length/2, flat_top_y - rect_cut_height/2, 0))
)
tri3d = tri3d.cut(rect_cut)

# Add a cylindrical hole near the base center
base_cyl_center = (base_length/2, 0.18)
base_cyl_diam = 0.13
tri3d = tri3d.faces('>Z').workplane().center(*base_cyl_center).hole(base_cyl_diam)

# Final rotation and translation (example: align base with XY, center at origin)
tri3d = tri3d.rotate((0,0,0), (0,0,1), 0).translate((-base_length/2, -height/2, 0))

# Export STL
tri3d.val().exportStl("ToT.stl")