import cadquery as cq

# Dimensional parameters
rect_length = 0.477273
rect_height = 0.2727275
tri_base = 0.204545
prism_width = 0.75

# Rectangle corners (centered at origin for simplicity)
x0 = -rect_length / 2
x1 = rect_length / 2
y0 = 0
y1 = rect_height

# Triangle base (centered on top of rectangle)
tri_base_x0 = -tri_base / 2
tri_base_x1 = tri_base / 2
tri_base_y = rect_height

# Compute triangle apex (isosceles, above center)
# The apex is above the center of the rectangle by a height h_t such that the two sides of the triangle meet at equal distances
# Since only the base is given, we can make the triangle isosceles with apex at (0, y2), where y2 = y1 + h_t
# We'll just make the apex at (0, y2), but the height h_t is not specified; for a pentagonal look, let us choose h_t equal to (rect_length - tri_base)/2
# so the two triangle legs have same length as rectangle's slant sides
tri_height = (rect_length - tri_base) / 2
tri_apex_y = tri_base_y + tri_height

# Define 2D points for profile, starting from bottom left, go CCW
pts = [
    (x0, y0),                                 # Bottom left
    (x1, y0),                                 # Bottom right
    (x1, y1),                                 # Top right of rectangle
    (tri_base_x1, tri_base_y),                # Right base of triangle
    (0, tri_apex_y),                          # Triangle apex (top)
    (tri_base_x0, tri_base_y),                # Left base of triangle
    (x0, y1)                                  # Top left of rectangle
]

result = cq.Workplane("XY").polyline(pts).close().extrude(prism_width)
result.val().exportStl("MCTS_with_Const.stl")