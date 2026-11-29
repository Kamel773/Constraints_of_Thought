import cadquery as cq

# Parameters
base_length = 0.676776
profile_height = 0.20312  # width along y-axis (thickness of the profile before extrusion)
extrude_depth = 0.75
translate_x = -0.349931

# Key points for the mountain profile (front view)
# x positions along the base (from left to right)
x0 = 0.0  # leftmost base
x1 = 0.149  # first peak (the placement is arbitrary but must keep the total base 0.676776)
x2 = 0.215  # first trough between 1st and 2nd triangle
x3 = 0.338  # center peak (equilateral triangle)
x4 = 0.427  # second trough
x5 = base_length  # rightmost base

# Heights (y values)
y_base = 0.0
peak1 = 0.102138
trough1 = 0.059507
peak2 = 0.135891
trough2 = 0.05773
peak3 = 0.089704

# 2D profile points (left to right, forming the mountain silhouette)
profile_pts = [
    (x0, y_base),           # left base
    (x1, peak1),           # first peak (scalene triangle)
    (x2, trough1),         # first trough
    (x3, peak2),           # center peak (equilateral triangle)
    (x4, trough2),         # second trough
    (x5, peak3),           # third peak (scalene triangle)
    (x5, y_base),          # right base
    (x0, y_base)           # close the profile
]

# Build the profile on the XY plane (z is the extrusion direction)
wp = cq.Workplane("XY")
mountain_profile = wp.polyline(profile_pts).close()
# Extrude perpendicular to the profile (along the z-axis)
solid = mountain_profile.extrude(extrude_depth)
# Recenter along y so the thickness is symmetric about y=0
solid = solid.translate((0, -profile_height/2, 0))
# Move to correct x position
result = solid.translate((translate_x, 0, 0))

result.val().exportStl("MCTS_with_Const.stl")
