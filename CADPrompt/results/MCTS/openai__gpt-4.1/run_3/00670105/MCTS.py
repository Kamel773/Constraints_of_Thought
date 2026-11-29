import cadquery as cq

# Dimensions
rect_length = 0.477273      # X direction (width of base)
rect_height = 0.2727275    # Y direction (height of rectangle)
tri_base = 0.204545        # Length of triangle base (must be <= rect_length)
prism_width = 0.75         # Extrusion width (Z direction)

# Rectangle: centered at origin (0,0), base at y=0
offset_x = 0.0  # center at x=0
offset_y = 0.0  # base at y=0

# Rectangle corners
rect_left = -rect_length/2
rect_right = rect_length/2
rect_bottom = 0.0
rect_top = rect_height

# Triangle base is centered on rectangle's top edge
t_base_left = -tri_base/2  # Correct variable name
tri_base_left = t_base_left  # Define 'tri_base_left' to fix the NameError
tri_base_right = tri_base/2
tri_base_y = rect_top
# Triangle apex is directly above the base center
tri_apex_x = 0.0
# Let's compute the apex y so the triangle is isosceles; we can pick a reasonable height, but as not specified, we'll make the two sides equal to the base for a regular isosceles triangle.
# For isosceles triangle with side s and base b, height h = sqrt(s**2 - (b/2)**2), but s is not specified. We'll just use the 'pointy pentagon' style: extend the triangle upward so the pentagon looks proportioned.
# Let's extend it by the same height as the rectangle for a symmetric look:
tri_height = rect_height
tri_apex_y = tri_base_y + tri_height

# Define pentagon points (in order)
p1 = (rect_left, rect_bottom)      # lower left
p2 = (rect_right, rect_bottom)     # lower right
p3 = (rect_right, rect_top)        # upper right (rectangle top right)
p4 = (tri_base_right, tri_base_y)  # triangle base right
p5 = (tri_apex_x, tri_apex_y)      # triangle apex (top)
p6 = (tri_base_left, tri_base_y)   # triangle base left
p7 = (rect_left, rect_top)         # upper left (rectangle top left)

# Build wire in order (rectangle counterclockwise, then triangle)
pent_points = [p1, p2, p3, p4, p5, p6, p7]

# Build the profile and extrude
result = (
    cq.Workplane("XY")
    .polyline(pent_points)
    .close()
    .extrude(prism_width)
)

# Export as STL
result.val().exportStl("MCTS.stl")