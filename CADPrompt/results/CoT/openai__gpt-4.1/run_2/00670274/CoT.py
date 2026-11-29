import cadquery as cq

# Dimensions
length = 0.333015
width = 0.908225
height = 0.006055
cutout_size = 0.090822

# Create the main rectangle block
result = cq.Workplane("XY").box(length, width, height)

# Calculate positions for the corner cutouts (offset from center)
x_offset = (length / 2) - (cutout_size / 2)
y_offset = (width / 2) - (cutout_size / 2)

# List of (x, y) positions for the four corners
corner_positions = [
    ( x_offset,  y_offset),  # Top right
    (-x_offset,  y_offset),  # Top left
    (-x_offset, -y_offset),  # Bottom left
    ( x_offset, -y_offset),  # Bottom right
]

# Create the four square cutouts
for (x, y) in corner_positions:
    result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox') \
        .center(x, y) \
        .rect(cutout_size, cutout_size) \
        .cutBlind(-height)

# Export to STL
result.val().exportStl("CoT.stl")
