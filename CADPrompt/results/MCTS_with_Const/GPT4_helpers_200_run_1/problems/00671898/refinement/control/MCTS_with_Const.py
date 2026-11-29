import cadquery as cq

# Parameters
total_base_length = 0.676776
extrude_depth = 0.75
translate_x = -0.349931

# x positions along the base for the profile (left to right)
x0 = 0.0
x1 = 0.20312  # peak1
x2 = 0.27012  # trough1
x3 = 0.376776  # peak2 (center, equilateral)
x4 = 0.483432  # trough2
x5 = total_base_length  # peak3 (also rightmost base)

# y positions (heights) for peaks and troughs
base_y = 0.0
peak1 = 0.102138
trough1 = 0.059507
peak2 = 0.135891
trough2 = 0.05773
peak3 = 0.089704

# Define 2D profile points (counterclockwise, starting from left base)
profile_pts = [
    (x0, base_y),           # Left base
    (x1, peak1),            # First peak (leftmost triangle)
    (x2, trough1),          # Trough between first and second
    (x3, peak2),            # Center (equilateral) peak
    (x4, trough2),          # Trough between second and third
    (x5, peak3),            # Third peak (rightmost triangle)
    (x5, base_y),           # Right base
    (x0, base_y)            # Close loop to left base
]

# Create the 2D mountain profile
mountain_profile = cq.Workplane("XY").polyline(profile_pts).close()

# Extrude to 3D
solid = mountain_profile.extrude(extrude_depth)

# Translate along x-axis
result = solid.translate((translate_x, 0, 0))

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
