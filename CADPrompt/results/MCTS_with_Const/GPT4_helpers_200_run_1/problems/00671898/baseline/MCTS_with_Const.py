import cadquery as cq

# Parameters
base_length = 0.676776
base_width = 0.20312
extrude_depth = 0.75
translate_x = -0.349931

# Key y positions
base_y = 0

# x positions along the base for the profile points
x0 = 0.0  # start of base
x1 = 0.20312  # peak of first (left) triangle
x2 = 0.27012  # trough between first and second
x3 = 0.376776  # peak of center triangle
x4 = 0.483432  # trough between second and third
x5 = base_length  # peak of third (right) triangle

# y positions (heights) for peaks and troughs
peak1 = 0.102138
trough1 = 0.059507
peak2 = 0.135891  # center, equilateral triangle
trough2 = 0.05773
peak3 = 0.089704

# Define 2D profile points in order (counterclockwise)
profile_pts = [
    (x0, base_y),                 # Left base
    (x1, peak1),                  # First peak
    (x2, trough1),                # Trough between first and second
    (x3, peak2),                  # Center (equilateral) peak
    (x4, trough2),                # Trough between second and third
    (x5, peak3),                  # Third peak
    (base_length, base_y),        # Right base
    (x0, base_y)                  # Close loop to left base
]

# Build the 2D profile
wp = cq.Workplane("XY")
mountain_profile = wp.polyline(profile_pts).close()

# Extrude the profile
solid = mountain_profile.extrude(extrude_depth)

# Translate along x axis
result = solid.translate((translate_x, 0, 0))

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
