import cadquery as cq

# Step 1: Sketch the main square base
main_square = (
    cq.Workplane("XY")
    .rect(0.75, 0.75)
    .extrude(0.25)
)

# Calculate the center coordinates for the small square so that its top-right corner aligns
# with the top-right corner of the main square
main_size = 0.75
small_size = 0.15

# The top-right corner of the main square is at (main_size/2, main_size/2)
# The small square's center must be at:
# x_center = (main_size/2) - (small_size/2)
# y_center = (main_size/2) - (small_size/2)
small_center = (main_size/2 - small_size/2, main_size/2 - small_size/2)

# Step 2: Cut the small square from the top face, negatively extruding by 0.5 units
result = (
    main_square
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=(small_center[0], small_center[1], 0))
    .rect(small_size, small_size)
    .cutBlind(-0.5)
)

# Export the result as STL
result.val().exportStl("MCTS.stl")