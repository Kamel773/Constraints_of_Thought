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

# Calculate the center of the small square so that its top-right corner touches the top-right corner of the main square
# Main square top-right corner: (main_size/2, main_size/2)
# Small square center: (main_size/2 - cutout_size/2, main_size/2 - cutout_size/2)

cutout_center_x = main_size / 2 - cutout_size / 2
cutout_center_y = main_size / 2 - cutout_size / 2

# Cut the small square at the top face
result = (
    result.faces(">Z")
    .workplane()
    .center(cutout_center_x, cutout_center_y)
    .rect(cutout_size, cutout_size)
    .cutBlind(-cutout_depth)
)

# Export
result.val().exportStl("CoT.stl")
