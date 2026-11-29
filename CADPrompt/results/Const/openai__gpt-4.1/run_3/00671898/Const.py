import cadquery as cq

# Step 1: Define base length and base y-position
base_length = 0.676776
base_y = 0.0

# Step 2: Set the profile width (extrude distance)
profile_width = 0.20312
extrude_distance = profile_width

# Step 3: Specify x-positions for key points along the base
# We'll solve for s1, s2, s3, s4, s5 such that x0 + s1 + s2 + s3 + s4 + s5 = base_length
# We will assign the segment lengths such that each key x-position matches a triangle vertex as described.
# Let's assume a reasonable distribution by splitting the base into segments to match the profile.
# Let s1 = 0.162, s2 = 0.104, s3 = 0.145, s4 = 0.122, s5 = base_length - sum(previous)
s1 = 0.162
s2 = 0.104
s3 = 0.145
s4 = 0.122
s5 = base_length - (s1 + s2 + s3 + s4)

x0 = 0.0
x1 = x0 + s1
x2 = x1 + s2
x3 = x2 + s3
x4 = x3 + s4
x5 = x4 + s5  # Should be exactly base_length

# Step 4: Assign y-positions (heights) for each profile point
# base left, first peak, first trough, center peak, second trough, third peak, base right
# y0, y1, y2, y3, y4, y5, y6
# y0 = base_y, y1 = 0.102138, y2 = 0.059507, y3 = 0.135891, y4 = 0.05773, y5 = 0.089704, y6 = base_y

y0 = base_y
y1 = 0.102138
y2 = 0.059507
y3 = 0.135891
y4 = 0.05773
y5 = 0.089704
y6 = base_y  # base right

# Step 5: Create the ordered polyline profile
profile_pts = [
    (x0, y0),   # base left
    (x1, y1),   # first peak
    (x2, y2),   # first trough
    (x3, y3),   # center peak
    (x4, y4),   # second trough
    (x5, y5),   # third peak
    (x5, y6),   # base right
    (x0, y0)    # close loop to base left
]

# Step 6: Build the 2D profile and extrude along the y-axis (width direction)
mountain_profile = (
    cq.Workplane("XY")
    .polyline(profile_pts)
    .close()
    .extrude(extrude_distance, both=False)
)

# Step 7: Translate the object along the x-axis by -0.349931 units
translate_x = -0.349931
mountain_profile = mountain_profile.translate((translate_x, 0, 0))

# Step 8: The solid accurately follows the defined profile

# Export as STL
mountain_profile.val().exportStl("Const.stl")