import cadquery as cq

# Dimensions
base_size = 0.75
base_height = 0.25
cut_size = base_size / 5  # 0.15
cut_depth = 0.5

# Create the main extruded square
result = (
    cq.Workplane("XY")
    .rect(base_size, base_size)
    .extrude(base_height)
)

# Calculate bottom-left corner of the cut square so that its top-right corner matches the base's top-right
cut_x = (base_size / 2) - cut_size  # shift right edge to base's right edge
cut_y = (base_size / 2) - cut_size  # shift top edge to base's top edge

# Cut the smaller square from the top-right corner
result = (
    result
    .faces("<Z")  # Select the top face
    .workplane()
    .center(cut_x, cut_y)
    .rect(cut_size, cut_size)
    .extrude(-cut_depth)
)

# Export to STL
result.val().exportStl("CoT.stl")
