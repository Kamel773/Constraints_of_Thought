import cadquery as cq

# Dimensions
main_size = 0.75
main_height = 0.25
cut_size = main_size / 5  # 0.15
cut_depth = 0.5

# Create the main square and extrude
result = (
    cq.Workplane("XY")
    .rect(main_size, main_size)
    .extrude(main_height)
)

# Calculate the position for the smaller square so that their top-right corners touch
# Main square center is at (0, 0)
# Top-right corner of the main square: (main_size/2, main_size/2)
# To ensure the smaller square's top-right corner touches this, its center should be at:
# (main_size/2 - cut_size/2, main_size/2 - cut_size/2)
cut_center_x = (main_size / 2) - (cut_size / 2)
cut_center_y = (main_size / 2) - (cut_size / 2)

# Cut the smaller square by negatively extruding it downwards
result = (
    result.faces(">Z")
    .workplane()
    .center(cut_center_x, cut_center_y)
    .rect(cut_size, cut_size)
    .cutBlind(-cut_depth)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")