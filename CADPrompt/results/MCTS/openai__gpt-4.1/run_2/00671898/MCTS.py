import cadquery as cq

# Define the coordinates for the mountain profile (front view)
# The profile is a polyline connecting the following points in order:
# (x, y) pairs; base is at y=0, width along x
#
# Let us assign the following points:
# 1. Leftmost base point: (0, 0)
# 2. First peak: (x1, y1) = (a, 0.102138)
# 3. First trough: (x2, y2) = (b, 0.059507)
# 4. Center peak: (x3, y3) = (c, 0.135891)
# 5. Second trough: (x4, y4) = (d, 0.05773)
# 6. Third peak: (x5, y5) = (e, 0.089704)
# 7. Rightmost base: (base_length, 0)
#
# We need to distribute the points along the x-axis so that the whole profile fits in base_length = 0.676776 units.
# We'll choose reasonable x-positions for each feature, ensuring the triangles are connected and the central triangle is equilateral.

base_length = 0.676776
base_width = 0.20312  # Not used directly, as the profile is extruded in Z
extrude_depth = 0.75
translate_x = -0.349931

# Assign x-coordinates proportionally along the base, ensuring peaks/troughs are not on top of each other
# Let's distribute the base into segments
# For example, let the base segments between points be [a, b, c, d, e, f]:
# 0 - x1 - x2 - x3 - x4 - x5 - base_length
# We'll assign the x-positions as fractions of the base_length

x0 = 0.0
x1 = 0.16 * base_length  # First peak
x2 = 0.28 * base_length  # First trough
x3 = 0.5  * base_length  # Center peak (equilateral)
x4 = 0.68 * base_length  # Second trough
x5 = 0.84 * base_length  # Third peak
x6 = base_length        # Rightmost base

y0 = 0.0
# Heights from problem statement
y1 = 0.102138
# trough between first and second
y2 = 0.059507
y3 = 0.135891
# trough between second and third
y4 = 0.05773
y5 = 0.089704
y6 = 0.0

# Define the points in order, forming the mountain profile
profile_pts = [
    (x0, y0),      # left base
    (x1, y1),      # first peak
    (x2, y2),      # first trough
    (x3, y3),      # center peak
    (x4, y4),      # second trough
    (x5, y5),      # third peak
    (x6, y6)       # right base
]

# Create the sketch, extrude, and translate
result = (
    cq.Workplane("XY")
      .polyline(profile_pts)
      .close()
      .extrude(extrude_depth)
      .translate((translate_x, 0, 0))
)

# Export the result
result.val().exportStl("MCTS.stl")