import cadquery as cq

# Parameters
total_base = 0.676776
base_y = 0.0
extrude_depth = 0.75
translate_x = -0.349931

# Peaks and troughs (y-values)
peak1_y = 0.102138
trough12_y = 0.059507
peak2_y = 0.135891
trough23_y = 0.05773
peak3_y = 0.089704

# Base width (x-direction)
base_width = 0.20312

# Calculate x-locations of key points
# We will proportionally distribute the points along the base according to the description.
# For three triangles, there are 4 key base points: start, trough1, trough2, end
# We'll assume the following reasonable partition:

# Assume the base is split into three segments for the three triangles
seg1 = total_base / 3  # left triangle base
seg2 = total_base / 3  # center (equilateral) triangle base
seg3 = total_base / 3  # right triangle base

x0 = 0  # leftmost point
x1 = seg1  # trough between 1st and 2nd triangle
x2 = seg1 + seg2  # trough between 2nd and 3rd triangle
x3 = total_base  # rightmost point

# Now specify the points in order, starting from left base, up to peak1, down to trough12, up to peak2, down to trough23, up to peak3, down to right base
# The profile is a closed polygon starting at (x0, base_y)

pts = [
    (x0, base_y),                     # left base
    (x0 + seg1/2, peak1_y),           # peak of 1st triangle
    (x1, trough12_y),                 # trough between 1st and 2nd
    (x1 + seg2/2, peak2_y),           # peak of 2nd (center, equilateral) triangle
    (x2, trough23_y),                 # trough between 2nd and 3rd
    (x2 + seg3/2, peak3_y),           # peak of 3rd triangle
    (x3, base_y)                      # right base
]

# Close the profile by returning to starting point
profile_pts = [ (x, y) for x, y in pts ]

# Make 2D profile and extrude
result = (
    cq.Workplane("XY")
    .polyline(profile_pts)
    .close()
    .extrude(extrude_depth)
    .translate((translate_x, 0, 0))
)

# Export as STL
result.val().exportStl("CoT.stl")