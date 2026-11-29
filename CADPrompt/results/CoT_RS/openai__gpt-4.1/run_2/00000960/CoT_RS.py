import cadquery as cq

# Dimensions
main_length = 0.75
main_width = 0.75
main_height = 0.00195

small_length = 0.281257
small_width = 0.0625

# Create main rectangle (box)
main_rect = (
    cq.Workplane("XY")
    .box(main_length, main_width, main_height, centered=(True, True, False))
)

# Calculate the position for the smaller rectangle
# The bottom face of both rectangles will be at z=0
# Place the small rectangle so it connects to the right edge, halfway up vertically
# Main rectangle is centered at (0,0), so right edge x = main_length / 2
# For y: starting halfway up the main rectangle's height: main_width/2 - small_width/2
small_x = main_length / 2 + small_length / 2
small_y = (main_width / 2) - (small_width / 2)

# Create the smaller rectangle and union it with the main
result = (
    main_rect.union(
        cq.Workplane("XY")
        .transformed(offset=(small_x, small_y, 0))
        .box(small_length, small_width, main_height, centered=(True, True, False))
    )
)

# Export the shape
result.val().exportStl("CoT_RS.stl")
