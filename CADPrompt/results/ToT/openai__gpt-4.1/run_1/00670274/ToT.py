import cadquery as cq

# Dimensions
length = 0.333015
width = 0.908225
height = 0.006055
cutout_size = 0.090822

# Create the main rectangle (box)
rect = cq.Workplane("XY").box(length, width, height)

# Define the positions for the 4 cutouts (corners)
x_offset = (length / 2) - (cutout_size / 2)
y_offset = (width / 2) - (cutout_size / 2)

corner_positions = [
    ( x_offset,  y_offset),  # Top Right
    (-x_offset,  y_offset),  # Top Left
    (-x_offset, -y_offset),  # Bottom Left
    ( x_offset, -y_offset),  # Bottom Right
]

# Cut squares at each corner
for (x, y) in corner_positions:
    rect = rect.faces('>Z').workplane(centerOption='CenterOfMass').transformed(offset=(x, y, 0)).rect(cutout_size, cutout_size, forConstruction=False).cutBlind(-height)

# Export to STL
rect.val().exportStl('ToT.stl')