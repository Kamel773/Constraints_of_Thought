import cadquery as cq

# Parameters
base_length = 0.676776
base_y = 0.0
base_width = 0.20312
extrude_height = 0.75
x_translate = -0.349931

# Given mountain profile keypoints (from left to right):
# We will assume the base starts at (0, 0), and the total base length is split as follows:
# Peaks and troughs are along the x axis at specific positions corresponding to the profile.
# The order of points (x, y) is as follows (starting at the leftmost base):
# 0.0: start of base
# x1: peak of first triangle
# x2: trough between first and second triangle
# x3: peak of center triangle (equilateral)
# x4: trough between center and third triangle
# x5: peak of third triangle
# x6: end of base
#
# Heights (y) for the peaks and troughs are given, but we need to assign x positions such that:
# - The center triangle is equilateral (its base length equals its height * 2 / sqrt(3)),
# - The two side triangles are acute scalene and fill the rest of the base.
#
# Let us define the base positions as follows:
x0 = 0.0
# Estimate the x positions based on the relative base lengths. Let the center triangle be centered.
center_peak_y = 0.135891
center_base_length = center_peak_y * 2 / 3**0.5  # base = height * 2 / sqrt(3)
center_base_start = (base_length - center_base_length) / 2
center_base_end = center_base_start + center_base_length
# Now assign coordinates:
x1 = center_base_start / 2  # peak of first triangle, roughly at 1/4th of base
x2 = center_base_start      # trough between first and second
x3 = (center_base_start + center_base_end) / 2  # peak of center triangle (centered)
x4 = center_base_end        # trough between center and third
x5 = center_base_end + (base_length - center_base_end) / 2  # peak of third triangle
x6 = base_length           # end of base

# Given heights at peaks and troughs:
h1 = 0.102138  # peak of first triangle
h2 = 0.059507  # trough between first and second
h3 = 0.135891  # peak of center triangle (equilateral)
h4 = 0.05773   # trough between center and third
h5 = 0.089704  # peak of third triangle

# Define the ordered polyline points for the profile (front view, left to right):
profile_pts = [
    (x0, base_y),         # left base
    (x1, h1),             # peak of first triangle
    (x2, h2),             # trough between first and second
    (x3, h3),             # peak of center triangle
    (x4, h4),             # trough between center and third
    (x5, h5),             # peak of third triangle
    (x6, base_y),         # right base
    (x6, base_y - base_width), # right base, bottom
    (x0, base_y - base_width)  # left base, bottom
]

# Create the 2D mountain profile
wp = cq.Workplane("XY").polyline(profile_pts).close()

# Extrude the profile
result = wp.extrude(extrude_height)

# Translate along x-axis
result = result.translate((x_translate, 0, 0))

# Export to STL
result.val().exportStl("MCTS_with_CoT.stl")