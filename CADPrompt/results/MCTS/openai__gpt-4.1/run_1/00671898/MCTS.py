import cadquery as cq

# Coordinates for the profile (mountain peaks and troughs)
# We'll define the 2D profile as a closed polyline
# The profile starts at (0,0), moves along the base, and specifies heights at given x positions

# Given parameters:
# total_base_length = 0.676776
# width_of_base = 0.20312
# extrusion_depth = 0.75
# translation_x = -0.349931
# Peaks and troughs (relative to base):
#   Peak 1: x1, y1 = ?, 0.102138
#   Trough 1-2: x2, y2 = ?, 0.059507
#   Peak 2 (center): x3, y3 = ?, 0.135891
#   Trough 2-3: x4, y4 = ?, 0.05773
#   Peak 3: x5, y5 = ?, 0.089704
# We'll distribute the x coordinates along the base as follows.

# For clarity, let's define the points along the X axis:
# Let's assume start at x=0, and place the points in order, with the total base = 0.676776
# There are 6 x-positions: left base, peak 1, trough 1-2, peak 2, trough 2-3, peak 3, right base

# Let's distribute the x positions proportionally so that the triangles are connected and match the description.
# We'll define the base as from x=0 to x=0.676776

base_length = 0.676776
profile_height = 0.20312  # Not used directly, but width of base if needed
extrude_depth = 0.75
translate_x = -0.349931

# Arbitrary proportional x-positions for the profile, with 7 points (start, 1st peak, 1st trough, 2nd peak, 2nd trough, 3rd peak, end)
# For a visually pleasing mountain profile, let's set the x positions at visually logical intervals
x0 = 0.0                          # left base
x1 = 0.13 * base_length           # peak 1
x2 = 0.27 * base_length           # trough 1-2
x3 = 0.50 * base_length           # peak 2 (center)
x4 = 0.68 * base_length           # trough 2-3
x5 = 0.83 * base_length           # peak 3
x6 = base_length                  # right base

# Corresponding y positions (heights) for each x position
# Base points at y=0
# Peaks and troughs as specified
profile_pts = [
    (x0, 0.0),                         # left base
    (x1, 0.102138),                     # peak 1
    (x2, 0.059507),                     # trough between 1st and 2nd
    (x3, 0.135891),                     # peak 2 (center, equilateral)
    (x4, 0.05773),                      # trough between 2nd and 3rd
    (x5, 0.089704),                     # peak 3
    (x6, 0.0)                           # right base
]

# Build the 2D profile as a closed wire (polygon)
mountain_profile = (
    cq.Workplane("XY")
    .polyline(profile_pts)
    .close()
)

# Extrude to 3D
mountain_3d = mountain_profile.extrude(extrude_depth)

# Translate along x-axis
mountain_3d = mountain_3d.translate((translate_x, 0, 0))

# Export to STL
mountain_3d.val().exportStl("MCTS.stl")