import cadquery as cq

# Dimensions
rect_height = 0.2727275
rect_length = 0.477273
tri_base = 0.204545
prism_width = 0.75

# Compute key X coordinates
x0 = -rect_length / 2  # left of rectangle
x1 = rect_length / 2   # right of rectangle
x2 = -tri_base / 2     # left of triangle base (on top)
x3 = tri_base / 2      # right of triangle base (on top)

# Y coordinates
y0 = 0  # bottom
y1 = rect_height  # top of rectangle / base of triangle
# The triangle's apex y-coordinate:
y2 = rect_height + (rect_length - tri_base) / 2  # reasonable height for symmetric pentagon

# Define pentagon vertices in order (start from bottom left, counterclockwise)
pts = [
    (x0, y0),           # bottom left
    (x1, y0),           # bottom right
    (x3, y1),           # top right of rectangle (right of triangle base)
    (0, y2),            # apex
    (x2, y1),           # top left of rectangle (left of triangle base)
]

# Build the 2D pentagon profile
pent_profile = cq.Workplane("XY").polyline(pts).close()

# Extrude to make pentagonal prism
pent_prism = pent_profile.extrude(prism_width)

# Export to STL
pent_prism.val().exportStl("CoT.stl")
