import cadquery as cq

# Dimensions
rect_width = 1.30586
rect_height = 0.616516
triangle_total_height = 1.25576  # total height from base to pentagon apex
extrude_height = 0.023051

# Small triangle cutout dimensions
cutout_base = 0.019678
cutout_height = 0.101205

# Calculate the triangle (pentagon top) apex height above the rectangle
top_triangle_height = triangle_total_height - rect_height

# Base coordinate for the rectangle (centered at (0,0))
half_w = rect_width / 2
half_h = rect_height / 2

# Rectangle corners (counterclockwise from bottom left)
rect_pts = [
    (-half_w, -half_h),           # bottom left
    (half_w, -half_h),            # bottom right
    (half_w, half_h),             # top right
    (-half_w, half_h)             # top left
]

# Top triangle (isosceles) points
# Base is top edge of rectangle, apex directly above center at correct height
top_apex = (0, half_h + top_triangle_height)

# Start pentagon outline from bottom left, go counterclockwise
pentagon_pts = [
    rect_pts[0],  # bottom left
    rect_pts[1],  # bottom right
    rect_pts[2],  # top right
    top_apex,     # pentagon apex
    rect_pts[3]   # top left
]

# Define left cutout triangle
left_cutout_base_center = rect_pts[0]  # bottom-left corner
left_cutout_pts = [
    left_cutout_base_center,
    (left_cutout_base_center[0] + cutout_base, left_cutout_base_center[1]),
    (left_cutout_base_center[0], left_cutout_base_center[1] + cutout_height)
]

# Define right cutout triangle
right_cutout_base_center = rect_pts[1]  # bottom-right corner
right_cutout_pts = [
    right_cutout_base_center,
    (right_cutout_base_center[0] - cutout_base, right_cutout_base_center[1]),
    (right_cutout_base_center[0], right_cutout_base_center[1] + cutout_height)
]

# Make the pentagon face
pentagon_face = cq.Workplane("XY").polyline(pentagon_pts).close()

# Make cutout polygons as faces, extrude them so they can be cut from the solid
left_cutout = cq.Workplane("XY").polyline(left_cutout_pts).close().extrude(extrude_height * 2)
right_cutout = cq.Workplane("XY").polyline(right_cutout_pts).close().extrude(extrude_height * 2)

# Extrude pentagon face to get solid
plate = pentagon_face.extrude(extrude_height)
# Cut out the left and right triangles
plate = plate.cut(left_cutout).cut(right_cutout)

# Rotate by -90 deg around Z, then translate to (0.605354, -0.75, 0)
plate = (
    plate
    .rotate((0, 0, 0), (0, 0, 1), -90)
    .translate((0.605354, -0.75, 0))
)

# Export to STL
plate.val().exportStl("MCTS.stl")