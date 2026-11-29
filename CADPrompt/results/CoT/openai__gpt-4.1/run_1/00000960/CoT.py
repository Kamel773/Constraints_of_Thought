import cadquery as cq

# Step 1: Create the main rectangle (box)
main_length = 0.75
main_width = 0.75
main_height = 0.00195
main_box = cq.Workplane("XY").box(main_length, main_width, main_height)

# Step 2: Create the second, smaller rectangle (box)
small_length = 0.281257
small_width = 0.0625
small_height = main_height  # Same height as main box

# The main box is centered at the origin. Its right edge x = main_length / 2.
# The small rectangle should be attached to the right edge, starting halfway up the main box's height (y-axis).
# Calculate the center position for the small rectangle:
# x: right edge plus half of small rectangle's length
small_x = main_length / 2 + small_length / 2
# y: halfway up the main box plus half of small rectangle's width (since 'starting halfway up' means the small rectangle's bottom aligns with main box center)
small_y = (main_width / 2) - (small_width / 2)
# z: centered
small_z = 0

small_box = cq.Workplane("XY").box(small_length, small_width, small_height).translate((small_x, small_y, small_z))

# Step 3: Combine the two solids
result = main_box.union(small_box)

# Step 4: Export as STL
result.val().exportStl("CoT.stl")
