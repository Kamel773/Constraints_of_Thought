import cadquery as cq

# Parameters
base_total_length = 0.676776
base_y = 0.0
base_width = 0.20312
extrude_depth = 0.75
translate_x = -0.349931

# Key heights for mountain peaks/troughs
y_peak1 = 0.102138
y_trough1 = 0.059507
y_peak2 = 0.135891
y_trough2 = 0.05773
y_peak3 = 0.089704

# Define x-positions of key points along the base
x0 = 0.0
x1 = base_total_length * 1/6  # peak1
x2 = base_total_length * 2/6  # trough1
x3 = base_total_length * 3/6  # peak2 (center)
x4 = base_total_length * 4/6  # trough2
x5 = base_total_length * 5/6  # peak3
x6 = base_total_length       # right base

# List of profile points, in order (left-to-right)
# The polyline should only specify each unique corner once, and .close() will seal the loop.
profile_pts = [
    (x0, base_y),                        # Left base
    (x1, y_peak1),                       # Peak 1
    (x2, y_trough1),                     # Trough between 1st and 2nd
    (x3, y_peak2),                       # Peak 2 (center)
    (x4, y_trough2),                     # Trough between 2nd and 3rd
    (x5, y_peak3),                       # Peak 3
    (x6, base_y)                         # Right base
]

# Create the 2D profile
mountain_profile = cq.Workplane("XY").polyline(profile_pts).close()

# Extrude the profile to form a 3D solid
mountain_3d = mountain_profile.extrude(extrude_depth)

# Move to center along Y, so the base is centered on width
mountain_3d = mountain_3d.translate((translate_x, -base_width/2, 0))

# Export as STL
mountain_3d.val().exportStl("CoT.stl")
