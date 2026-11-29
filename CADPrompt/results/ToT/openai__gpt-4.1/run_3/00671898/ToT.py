import cadquery as cq

# Parameters
total_length = 0.676776
base_y = 0.0
base_width = 0.20312
extrude_depth = 0.75
translate_x = -0.349931

# Heights at key points (y)
peak1_y = 0.102138
trough12_y = 0.059507
peak2_y = 0.135891
trough23_y = 0.05773
peak3_y = 0.089704

# Define x positions for points along the base
# We'll define the base as starting at x=0, ending at x=total_length
# Pick relative positions for the peaks and troughs
# For visual balance, we can use reasonable fractions for x positions
# We'll use the following x positions:
# 0: left base, x0
# 1: peak1, x1
# 2: trough12, x2
# 3: peak2, x3
# 4: trough23, x4
# 5: peak3, x5
# 6: right base, x6

# For instance:
x0 = 0.0
x1 = 0.16 * total_length  # first mountain peak
x2 = 0.28 * total_length  # trough between 1st and center
x3 = 0.5 * total_length   # center mountain peak (equilateral)
x4 = 0.72 * total_length  # trough between center and 3rd
x5 = 0.84 * total_length  # third mountain peak
x6 = total_length         # right end of base

# Build the profile points (x, y):
profile_pts = [
    (x0, base_y),            # left base
    (x1, peak1_y),           # peak of first mountain
    (x2, trough12_y),        # trough between first and center
    (x3, peak2_y),           # peak of center mountain (equilateral)
    (x4, trough23_y),        # trough between center and third
    (x5, peak3_y),           # peak of third mountain
    (x6, base_y)             # right base
]

# Now make the lower rectangle for the base width
# We'll create a closed loop by going down at x6, back along the bottom edge, and up at x0
profile_pts += [
    (x6, -base_width),
    (x0, -base_width),
    (x0, base_y)
]

# Make the 2D profile
mountain_profile = (
    cq.Workplane('XY')
    .polyline(profile_pts)
    .close()
)

# Extrude the profile
mountain_3d = mountain_profile.extrude(extrude_depth)

# Translate along x-axis
mountain_3d = mountain_3d.translate((translate_x, 0, 0))

# Export as STL
mountain_3d.val().exportStl("ToT.stl")