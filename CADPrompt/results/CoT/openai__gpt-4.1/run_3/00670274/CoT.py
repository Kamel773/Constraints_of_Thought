import cadquery as cq

# Dimensions
length = 0.333015
width = 0.908225
height = 0.006055
cutout_size = 0.090822

# Create main rectangle block
main_block = cq.Workplane("XY").box(length, width, height)

# Calculate corner positions (relative to center)
x_offset = (length / 2) - (cutout_size / 2)
y_offset = (width / 2) - (cutout_size / 2)

# Positions for four corners
corner_positions = [
    ( x_offset,  y_offset),  # Top right
    (-x_offset,  y_offset),  # Top left
    ( x_offset, -y_offset),  # Bottom right
    (-x_offset, -y_offset),  # Bottom left
]

# Subtract cutouts at each corner
for (x, y) in corner_positions:
    main_block = main_block.faces('>Z').workplane(centerOption="CenterOfMass").transformed(offset=(x, y, 0)).rect(cutout_size, cutout_size).cutBlind(-height)

# Export to STL
main_block.val().exportStl("CoT.stl")
