import cadquery as cq

# Dimensions
main_length = 0.75
main_width = 0.75
main_height = 0.00195

small_length = 0.281257
small_width = 0.0625

# Create the main rectangle (box)
main_box = cq.Workplane("XY").box(main_length, main_width, main_height)

# Calculate the position for the smaller rectangle
# The right edge of the main rectangle is at x = main_length/2
# The small rectangle should start halfway up the main rectangle's height (y axis)
# So, its center y = (main_width/2) - (small_width/2)
# Z is the same as the main box, centered at 0
small_x = (main_length / 2) + (small_length / 2)
small_y = (main_width / 2) - (small_width / 2)
small_z = 0  # same base height

# Create the smaller rectangle and combine with main_box
result = (
    main_box
    .union(
        cq.Workplane("XY")
        .transformed(offset=(small_x, small_y, 0))
        .box(small_length, small_width, main_height)
    )
)

# Export as STL
result.val().exportStl("CoT_RS.stl")