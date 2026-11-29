import cadquery as cq

# Dimensions
length = 0.75
width = 0.28043
height = 0.02045

cut_length = 0.318403
cut_width = 0.157741
cut_depth = height + 1e-3  # ensure cut goes through

# Calculate cut-out position
# Centered along length, offset along width by 0.021963 above midpoint
cut_center_x = 0  # centered along length
cut_center_y = 0.021963  # offset from width center

# Create base prism
result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, True))
)

# Cut the inner rectangle
result = (
    result
    .faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .center(cut_center_x, cut_center_y)
    .rect(cut_length, cut_width, centered=True)
    .cutBlind(-cut_depth)
)

# Rotate -90 degrees around X-axis and center at origin
result = result.rotate((0, 0, 0), (1, 0, 0), -90)

# Export the STL
result.val().exportStl("CoT_RS.stl")
