import cadquery as cq

# Parameters
total_base_length = 0.676776  # x range
base_y = 0  # y base
extrude_depth = 0.75  # extrusion depth
base_width = 0.20312  # not used in profile, just for reference

# Heights at key points
y_peak1 = 0.102138
y_trough1 = 0.059507
y_peak2 = 0.135891
y_trough2 = 0.05773
y_peak3 = 0.089704

# Let's assign x coordinates to each key point, starting from x=0
# We need 6 points for the top profile:
# 1. Left base (x0, 0)
# 2. Peak1 (x1, y_peak1)
# 3. Trough1 (x2, y_trough1)
# 4. Peak2 (x3, y_peak2)
# 5. Trough2 (x4, y_trough2)
# 6. Peak3 (x5, y_peak3)
# 7. Right base (x6,0)

# We'll distribute the x values proportionally (but you could tune these for desired mountain spacing)
# For a natural look, let's try this:
x0 = 0.0
x1 = total_base_length * 0.15  # left peak
x2 = total_base_length * 0.28  # trough between 1 & 2
x3 = total_base_length * 0.5   # central (equilateral) peak
x4 = total_base_length * 0.72  # trough between 2 & 3
x5 = total_base_length * 0.85  # right peak
x6 = total_base_length         # right base

# Construct the 2D profile polygon
profile_pts = [
    (x0, base_y),               # left base
    (x1, y_peak1),              # peak1
    (x2, y_trough1),            # trough1
    (x3, y_peak2),              # peak2 (center, equilateral)
    (x4, y_trough2),            # trough2
    (x5, y_peak3),              # peak3
    (x6, base_y),               # right base
    (x0, base_y)                # close the loop
]

# Create the 2D sketch
mountain_profile = cq.Workplane("XY").polyline(profile_pts).close()

# Extrude
mountain_3d = mountain_profile.extrude(extrude_depth)

# Translate along x-axis by -0.349931
mountain_3d = mountain_3d.translate((-0.349931, 0, 0))

# Export to STL
mountain_3d.val().exportStl("ToT.stl")