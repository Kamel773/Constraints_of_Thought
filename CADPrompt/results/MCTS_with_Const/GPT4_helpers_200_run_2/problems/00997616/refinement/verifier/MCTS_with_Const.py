import cadquery as cq

# Comments:
# - The rectangle width and height, triangle top, and corner cuts are constructed per request.
# - The extrusion height is set exactly to 0.023051 units.
# - The corner triangles are properly cut out, not just points in the outline.
# - The model is rotated -90 deg around Z and then translated so its center is at (0.605354, -0.75, 0).

# Dimensions
rect_width = 1.30586
rect_height = 0.616516
tri_total_height = 1.25576
tri_height = tri_total_height - rect_height
cut_base = 0.019678
cut_height = 0.101205
thickness = 0.023051

# Rectangle bottom left origin
bl_x = -rect_width / 2.0
bl_y = -rect_height / 2.0

# 2D sketch (rectangle with top triangle)
outline = [
    (bl_x + cut_base, bl_y),                                    # bottom left after cut
    (bl_x, bl_y + cut_height),                                 # bottom left up
    (bl_x, bl_y + rect_height),                               # top left corner
    (0, bl_y + rect_height + tri_height),                     # triangle tip
    (bl_x + rect_width, bl_y + rect_height),                  # top right corner
    (bl_x + rect_width, bl_y + cut_height),                   # bottom right up
    (bl_x + rect_width - cut_base, bl_y),                     # bottom right after cut
]

# Build the base profile
wp = cq.Workplane("XY").polyline(outline).close()
plate = wp.extrude(thickness)

# Cut out left bottom triangle
cut_left = (
    cq.Workplane("XY")
    .moveTo(bl_x, bl_y)
    .lineTo(bl_x + cut_base, bl_y)
    .lineTo(bl_x, bl_y + cut_height)
    .close()
    .extrude(thickness + 0.001)
)

# Cut out right bottom triangle
cut_right = (
    cq.Workplane("XY")
    .moveTo(bl_x + rect_width, bl_y)
    .lineTo(bl_x + rect_width - cut_base, bl_y)
    .lineTo(bl_x + rect_width, bl_y + cut_height)
    .close()
    .extrude(thickness + 0.001)
)

# Subtract the corner triangles
plate = plate.cut(cut_left).cut(cut_right)

# Rotate -90 deg about Z
plate = plate.rotate((0,0,0), (0,0,1), -90)

# Move center to (0.605354, -0.75, 0)
# Compute 3D center of current solid
center = plate.val().BoundingBox().center
shift = (
    0.605354 - center.x,
    -0.75 - center.y,
    0 - center.z
)
result = plate.translate(shift)

result.val().exportStl("MCTS_with_Const.stl")
