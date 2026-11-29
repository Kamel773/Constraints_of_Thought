import cadquery as cq

# Main rectangle dimensions
length = 0.333015
width = 0.908225
height = 0.006055

# Cutout (square) dimensions
cutout_size = 0.090822

# Create the main rectangular prism
rect = cq.Workplane("XY").box(length, width, height)

# Calculate the x, y positions for the cutouts (corners)
x_offset = (length / 2) - (cutout_size / 2)
y_offset = (width / 2) - (cutout_size / 2)

# List of corner positions (x, y)
cutout_positions = [
    ( x_offset,  y_offset),  # Top right
    (-x_offset,  y_offset),  # Top left
    (-x_offset, -y_offset),  # Bottom left
    ( x_offset, -y_offset),  # Bottom right
]

# Make the cutouts at each corner
result = rect
for pos in cutout_positions:
    result = result.faces('>Z').workplane(centerOption='CenterOfMass').transformed(offset=(pos[0], pos[1], 0)).rect(cutout_size, cutout_size).cutBlind(-height)

result.val().exportStl("CoT_RS.stl")