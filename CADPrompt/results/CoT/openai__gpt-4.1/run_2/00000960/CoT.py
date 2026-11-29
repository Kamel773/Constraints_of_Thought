import cadquery as cq

# Step 1: Create the base rectangle (box)
length1 = 0.75
width1 = 0.75
height1 = 0.00195

base = cq.Workplane("XY").box(length1, width1, height1)

# Step 2: Create the smaller rectangle (box)
length2 = 0.281257
width2 = 0.0625
height2 = height1  # same height for both

# Calculate placement for the second rectangle:
# The base rectangle is centered at (0,0), so its right edge is at x = +length1/2.
# The smaller rectangle should be attached to the right edge, starting halfway up the side (i.e., centered vertically on the right edge):
# The center of the small rectangle should be at x = length1/2 + length2/2
# and y = 0 (centered vertically)

x_pos = (length1 / 2) + (length2 / 2)
y_pos = 0
z_pos = 0  # same base height

small_rect = cq.Workplane("XY").box(length2, width2, height2).translate((x_pos, y_pos, 0))

# Step 3: Combine both solids
result = base.union(small_rect)

# Step 4: Export as STL
result.val().exportStl("CoT.stl")