import cadquery as cq

# Parameters
base_length = 0.676776
thickness = 0.75  # Extrusion depth (along Z)
profile_width = 0.20312  # Profile thickness (along Y)
translate_x = -0.349931

# Heights
peak1 = 0.102138
trough1 = 0.059507
peak2 = 0.135891
trough2 = 0.05773
peak3 = 0.089704

# Base division for triangles
# The center triangle is equilateral, side triangles are scalene
# We'll assign the center triangle base so its peak is centered in the middle third
center_base = base_length / 3
side_base = (base_length - center_base) / 2

# X positions
x0 = 0
x1 = x0 + side_base / 2            # Peak of first triangle
x2 = x0 + side_base                 # Trough1
x3 = x2 + center_base / 2           # Peak of center triangle
x4 = x2 + center_base               # Trough2
x5 = x4 + side_base / 2             # Peak of third triangle
x6 = base_length                    # End

# 2D profile points (front view, X-Z)
profile_pts = [
    (x0, 0),
    (x1, peak1),
    (x2, trough1),
    (x3, peak2),
    (x4, trough2),
    (x5, peak3),
    (x6, 0),
    (x6, -profile_width),
    (x0, -profile_width)
]

# Build profile and extrude
wp = cq.Workplane("XY")
mountain_profile = wp.polyline(profile_pts).close()
solid = mountain_profile.extrude(thickness)
# Translate along X axis
solid = solid.translate((translate_x, 0, 0))
result = solid
result.val().exportStl("MCTS_with_Const.stl")
