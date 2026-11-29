import cadquery as cq

# Parameters
total_base = 0.676776
base_height = 0.20312
extrude_depth = 0.75
translate_x = -0.349931

# Peaks and troughs (x, y)
# We'll define the base as starting at x=0, and the profile moves left-to-right.
# Points (x, y):
# 0: left base (0, 0)
# 1: first peak (p1_x, 0.102138)
# 2: first trough (t1_x, 0.059507)
# 3: center peak (p2_x, 0.135891)
# 4: second trough (t2_x, 0.05773)
# 5: third peak (p3_x, 0.089704)
# 6: right base (total_base, 0)

# For a continuous base, let's space the features along the x-axis.
# We'll assign normalized fractions along the base to each feature.
# For simplicity, let's use visually reasonable spacings:
# - First triangle: 0 -> 1/3 of base
# - Center triangle: 1/3 -> 2/3
# - Third triangle: 2/3 -> 1

b0 = 0.0
b1 = total_base / 3.0
b2 = total_base * 0.45  # trough between 1st and 2nd
b3 = total_base / 2.0
b4 = total_base * 0.7   # trough between 2nd and 3rd
b5 = total_base * 5/6.0 # third peak
b6 = total_base

profile_points = [
    (b0, 0.0),                        # left base
    (b1, 0.102138),                   # first peak
    (b2, 0.059507),                   # first trough
    (b3, 0.135891),                   # center peak
    (b4, 0.05773),                    # second trough
    (b5, 0.089704),                   # third peak
    (b6, 0.0),                        # right base
    (b6, -base_height),               # right bottom
    (b0, -base_height),               # left bottom
    (b0, 0.0)                         # close profile
]

# Create the workplane and draw the profile
mountain_profile = (
    cq.Workplane("XY")
    .polyline(profile_points)
    .close()
    .extrude(extrude_depth)
    .translate((translate_x, 0, 0))
)

# Export as STL
mountain_profile.val().exportStl("CoT_RS.stl")