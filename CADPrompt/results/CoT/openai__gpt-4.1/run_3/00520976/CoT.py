import cadquery as cq

# Define main square parameters
main_size = 0.75
main_height = 0.25

# Define cutout square parameters
cutout_size = main_size / 5  # 0.15
cutout_depth = 0.5  # how far to cut in Z

# Start with the main square block
result = (
    cq.Workplane("XY")
    .rect(main_size, main_size)
    .extrude(main_height)
)

# Calculate the lower-left corner of the cutout square so its top-right aligns with the main square's top-right
cutout_x = (main_size / 2) - cutout_size
cutout_y = (main_size / 2) - cutout_size

# Cut the smaller square from the top face
result = (
    result.faces(">Z").workplane(centerOption="CenterOfMass")
    .transformed(offset=(cutout_x, cutout_y, 0))
    .rect(cutout_size, cutout_size)
    .cutBlind(-cutout_depth)
)

# Export the result as STL
result.val().exportStl("CoT.stl")