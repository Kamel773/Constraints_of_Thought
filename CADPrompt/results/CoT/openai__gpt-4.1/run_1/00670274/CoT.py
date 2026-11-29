import cadquery as cq

# Dimensions
length = 0.333015
width = 0.908225
height = 0.006055
cutout_size = 0.090822

# Create base rectangle (box)
rect = cq.Workplane("XY").box(length, width, height)

# Calculate positions for the cutouts
x_offset = (length / 2) - (cutout_size / 2)
y_offset = (width / 2) - (cutout_size / 2)

# List of (x, y) positions for the 4 corners
corner_positions = [
    ( x_offset,  y_offset),  # Top Right
    (-x_offset,  y_offset),  # Top Left
    (-x_offset, -y_offset),  # Bottom Left
    ( x_offset, -y_offset),  # Bottom Right
]

# Cut the squares at each corner
for (x, y) in corner_positions:
    rect = rect.faces('>Z').workplane(centerOption='CenterOfBoundBox').transformed(offset=(x, y, 0)).rect(cutout_size, cutout_size).cutBlind(-height)

# Export the result to STL
rect.val().exportStl("CoT.stl")