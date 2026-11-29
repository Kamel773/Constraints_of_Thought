import cadquery as cq

# Dimensions
main_size = 0.75
main_height = 0.25
cutout_size = main_size / 5  # 0.15
cutout_depth = 0.5

# Create the main square and extrude
result = (
    cq.Workplane("XY")
    .rect(main_size, main_size)
    .extrude(main_height)
)

# Compute the position of the cutout's center
# The main square's top-right corner is at (main_size/2, main_size/2)
# The cutout's top-right corner should touch this, so its center is at:
# (main_size/2 - cutout_size/2, main_size/2 - cutout_size/2)
cutout_center_x = main_size / 2 - cutout_size / 2
cutout_center_y = main_size / 2 - cutout_size / 2

# Cut the smaller square from the top-right corner
result = (
    result
    .faces('>Z')
    .workplane()
    .center(cutout_center_x, cutout_center_y)
    .rect(cutout_size, cutout_size)
    .cutBlind(-cutout_depth)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")
