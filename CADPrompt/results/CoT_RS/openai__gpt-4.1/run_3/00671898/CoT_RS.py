import cadquery as cq

# Parameters
total_base = 0.676776
base_y = 0.0
base_width = 0.20312
extrude_depth = 0.75
translate_x = -0.349931

# X positions of base points (left to right)
# We'll assign the points so that the base starts at x=0 and ends at x=total_base
# The profile (left to right):
# 1. Base left (0), peak1, trough1, peak2, trough2, peak3, base right (total_base)
#
# We'll estimate the base X positions for the peaks/troughs to distribute the triangles according to the description.
# Let's assign reasonable spacings for three triangles:
# Let the first base segment (left triangle) = a
# The center triangle base = b
# The right triangle base = c
# a + b + c = total_base
# We'll choose b = 0.25*total_base (center triangle a bit smaller), and a = c = (total_base - b)/2
b = 0.25 * total_base
side = (total_base - b) / 2

# Points (x, y):
p0 = (0, base_y)  # Left base
p1 = (side/2, 0.102138)  # Peak of first (left) triangle
p2 = (side, 0.059507)    # Trough between first and center
p3 = (side + b/2, 0.135891)  # Peak of center triangle (equilateral)
p4 = (side + b, 0.05773)     # Trough between center and right
p5 = (side + b + side/2, 0.089704)  # Peak of right triangle
p6 = (total_base, base_y)   # Right base

# Now, create the profile polygon
mountain_profile = [p0, p1, p2, p3, p4, p5, p6]

# Create 2D profile
result = (
    cq.Workplane("XY")
    .polyline(mountain_profile)
    .close()
    .extrude(extrude_depth)
    .translate((translate_x, 0, 0))
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
