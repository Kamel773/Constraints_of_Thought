import cadquery as cq

# Triangle dimensions
base = 1.19143
height = 0.85714
radius_corner = 0.094286
outer_diam_corner = 0.214604
corner_hole_diam = 0.094286
thickness = 0.085714

# Top flat edge (chamfer/cut) - how much to cut off
flat_top_height = 0.85714  # From base to flat edge (almost at the top)
flat_cut = 0.075  # Distance to cut from the apex downward

# Calculate triangle vertices (isosceles, base centered at (0,0))
v1 = (-base/2, 0)  # Left base
v2 = (base/2, 0)   # Right base
v3 = (0, height)   # Apex

# Flat top (cutting the apex): offset apex downward by flat_cut
y_flat = height - flat_cut
# Find intersection points of triangle sides with y=y_flat
# Equation of left side: from v1 to v3
# (x, y) = v1 + t*(v3 - v1)
# y = 0 + t*(height-0) = t*height
# x = -base/2 + t*(0 + base/2)
# At y = y_flat, t = y_flat/height
left_flat_x = v1[0] + (v3[0] - v1[0])*y_flat/height
right_flat_x = v2[0] + (v3[0] - v2[0])*y_flat/height
flat_left = (left_flat_x, y_flat)
flat_right = (right_flat_x, y_flat)

# Create base triangle with flat top
points = [v1, v2, flat_right, flat_left]

tri = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

# Extrude to 3D
solid = tri.extrude(thickness)

# Fillet bottom corners (at v1 & v2 projected at z=0)
# Workplane at bottom face for easier edge selection
# We'll fillet only the base corners - those at v1 and v2

def is_near(point, target, tol=0.01):
    return abs(point.x - target[0]) < tol and abs(point.y - target[1]) < tol

# Only select edges at z=0 whose centers are near v1 and v2
bottom_edges = solid.edges("<Z")
fillet_edges = bottom_edges.filter(lambda e:
    is_near(e.Center(), v1) or is_near(e.Center(), v2)
)
solid = fillet_edges.fillet(radius_corner)

# Add circular holes near each corner
hole_offset = 0.14  # arbitrary small offset inward from each corner
hole_depth = thickness + 1

# Bottom left
hole1 = (v1[0] + hole_offset, v1[1] + hole_offset)
# Bottom right
hole2 = (v2[0] - hole_offset, v2[1] + hole_offset)
# Near flat top, average of flat_left and flat_right
hole3 = ((flat_left[0] + flat_right[0])/2, y_flat - hole_offset)

solid = (
    solid.faces('>Z').workplane(centerOption='CenterOfBoundBox')
    .pushPoints([hole1, hole2, hole3])
    .hole(corner_hole_diam)
)

# Cut rectangular section from flat top edge
rect_width = 0.36  # Width of rectangle to cut
rect_height = 0.14 # Height (depth) of cut
rect_center = (0, y_flat + rect_height/2 - 0.01)  # Slightly above flat edge
solid = (
    solid.faces('>Z').workplane(centerOption='CenterOfBoundBox')
    .center(rect_center[0], rect_center[1])
    .rect(rect_width, rect_height, forConstruction=False)
    .cutBlind(-thickness-0.01)
)

# Cut cylindrical hole near base center
base_hole_x = 0
base_hole_y = -0.17  # Slightly below base edge
base_hole_diam = 0.14
solid = (
    solid.faces('>Z').workplane(centerOption='CenterOfBoundBox')
    .center(base_hole_x, base_hole_y)
    .hole(base_hole_diam)
)

# Final alignment/rotation/translation if needed (example: rotate 180 deg about X)
solid = solid.rotate((0,0,0), (1,0,0), 180)

# Export to STL
solid.val().exportStl("CoT.stl")
