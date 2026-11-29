import cadquery as cq

# Dimensions from the description
base_length = 0.676776  # Total length of base
base_width = 0.20312    # The width (depth) of the base, but we'll extrude this much
extrude_depth = 0.75
x_translate = -0.349931

# Key heights
peak1_height = 0.102138
trough1_height = 0.059507
peak2_height = 0.135891
trough2_height = 0.05773
peak3_height = 0.089704

# We'll define the 2D profile points from left to right
# Let's choose base starts at x=0, y=0 (leftmost)

# We'll estimate positions along x for the peaks/troughs
# For a nice visual, let's set the base points as:
# Left base: (0,0)
# Trough1: (a, trough1_height)
# Peak1: (b, peak1_height)
# Trough2: (c, trough2_height)
# Peak2: (d, peak2_height)
# Trough3: (e, trough2_height)
# Peak3: (f, peak3_height)
# Right base: (base_length, 0)

# We'll assign fractions of base_length to each key point for reasonable triangle widths
# The profile should look like: /\_/\_/\

# Let's pick some reasonable x positions, making sure the center triangle is equilateral
# and the two side triangles are scalene but acute.

# Let's set (by fraction of base_length):
# Left base: 0
# Trough1: 0.12
# Peak1: 0.22
# Trough2: 0.34
# Peak2: 0.5
# Trough3: 0.66
# Peak3: 0.78
# Right base: 1

points = [
    (0, 0),  # Left base
    (base_length * 0.12, trough1_height),     # Trough between left and center
    (base_length * 0.22, peak1_height),      # Left peak
    (base_length * 0.34, trough1_height),    # Trough between left and center
    (base_length * 0.5, peak2_height),       # Center peak (equilateral)
    (base_length * 0.66, trough2_height),    # Trough between center and right
    (base_length * 0.78, peak3_height),      # Right peak
    (base_length, 0),                        # Right base
]

# Build the 2D profile
profile = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

# Extrude the profile
mountains = profile.extrude(extrude_depth)

# Translate along x-axis
mountains = mountains.translate((x_translate, 0, 0))

# Export to STL
mountains.val().exportStl("ToT.stl")