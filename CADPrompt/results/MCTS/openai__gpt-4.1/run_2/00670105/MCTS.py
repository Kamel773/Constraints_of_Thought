import cadquery as cq

# Dimensions
rect_length = 0.477273       # X (left-right)
rect_height = 0.2727275      # Y (bottom to top)
triangle_base = 0.204545     # X (base at top of rectangle)
prism_width = 0.75           # Z (extrusion depth)

# Calculate coordinates for pentagon vertices
# Bottom left and right of rectangle
bl = (-rect_length/2, 0)
br = (rect_length/2, 0)
# Top left and right of rectangle
trl = (-rect_length/2, rect_height)
trr = (rect_length/2, rect_height)
# Triangle base: centered at top edge of rectangle
tri_base_left = (-triangle_base/2, rect_height)
tri_base_right = (triangle_base/2, rect_height)
# Triangle apex: directly above the center of the rectangle's top edge
tri_apex = (0, rect_height + (triangle_base / 2))  # Height chosen so triangle is isoceles

# Polygon points: bottom left → bottom right → triangle base right → apex → triangle base left
pts = [bl, br, tri_base_right, tri_apex, tri_base_left]

# Create the pentagon profile
pent_profile = cq.Workplane("XY").polyline(pts).close()

# Extrude to make the prism
pent_prism = pent_profile.extrude(prism_width)

# Export as STL
pent_prism.val().exportStl("MCTS.stl")