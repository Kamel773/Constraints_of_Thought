import cadquery as cq

# Dimensions
total_width = 0.477273  # width of rectangle (bottom of pentagon)
rect_height = 0.2727275  # height of rectangle (lower part)
tri_base = 0.204545      # base of triangle (top of pentagon)
prism_width = 0.75       # extrusion amount

# Calculate points for 2D pentagon
# Bottom left
x0 = -total_width / 2
x1 = total_width / 2
# Triangular top base is centered
x2 = -tri_base / 2
x3 = tri_base / 2

# 2D points, starting from bottom left, counterclockwise
pts = [
    (x0, 0),                      # Bottom left
    (x1, 0),                      # Bottom right
    (x1, rect_height),            # Top right corner of rectangle
    (x3, rect_height),            # Right base of triangle
    (0, rect_height + (tri_base/2)), # Apex of triangle (height such that triangle is isosceles)
    (x2, rect_height),            # Left base of triangle
    (x0, rect_height)             # Top left corner of rectangle
]

# For a pentagonal shape, we only need 5 points, so remove one of the duplicate points.
# The triangle's apex y-coordinate can be computed so that the triangle is equilateral, but since only base is given, we can assume a height.
# Let's assume the triangle is isosceles and its height is equal to (tri_base / 2)
tri_height = tri_base / 2
apex_y = rect_height + tri_height

pentagon_pts = [
    (x0, 0),                  # Bottom left
    (x1, 0),                  # Bottom right
    (x1, rect_height),        # Top right
    (x3, rect_height),        # Right base of triangle
    (0, apex_y),              # Apex
    (x2, rect_height),        # Left base of triangle
    (x0, rect_height)         # Top left
]

# Remove the last duplicate point to make a closed wire
pentagon_pts = pentagon_pts[:-1]

result = (
    cq.Workplane("XY")
    .polyline(pentagon_pts)
    .close()
    .extrude(prism_width)
)

result.val().exportStl("CoT_RS.stl")
