import cadquery as cq

# Parameters
base_width = 0.676776
profile_thickness = 0.75
extrude_width = 0.20312
translate_x = -0.349931

# X positions along the base for the points (from left to right)
# We'll distribute the points along the base -- the user provides only heights and total base length, so we must assign x-positions.
# We'll assign them so that the base starts at x=0 and ends at x=base_width.
# Let’s define the key points:
#   P0: left base point (x0, 0)
#   P1: first peak (x1, y1=0.102138)
#   P2: first trough (x2, y2=0.059507)
#   P3: center peak (x3, y3=0.135891)
#   P4: second trough (x4, y4=0.05773)
#   P5: third peak (x5, y5=0.089704)
#   P6: right base point (x6, 0)
#
# We'll choose x0=0, x6=base_width, and space the other points so that the triangles look natural and the center triangle is equilateral.

# Assign x-positions, spacing the peaks/troughs across the base
# Let's try the following reasonable distribution:
x0 = 0.0
x1 = 0.13 * base_width  # first peak
x2 = 0.23 * base_width  # first trough
x3 = 0.5 * base_width   # center peak (centered)
x4 = 0.77 * base_width  # second trough
x5 = 0.87 * base_width  # third peak
x6 = base_width         # right base

y0 = 0.0
y1 = 0.102138
y2 = 0.059507
y3 = 0.135891
y4 = 0.05773
y5 = 0.089704
y6 = 0.0

# Define the profile points in 2D (XY plane)
profile_pts = [
    (x0, y0),   # left base
    (x1, y1),   # first peak
    (x2, y2),   # first trough
    (x3, y3),   # center peak
    (x4, y4),   # second trough
    (x5, y5),   # third peak
    (x6, y6)    # right base
]

# Create the wire and face, then extrude
result = (
    cq.Workplane("XY")
    .polyline(profile_pts)
    .close()
    .extrude(profile_thickness)
    .translate((translate_x, 0, 0))
)

# Export as STL
result.val().exportStl("CoT_RS.stl")