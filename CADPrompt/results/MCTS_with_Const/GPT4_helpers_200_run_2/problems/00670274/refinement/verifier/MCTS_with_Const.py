import cadquery as cq

# Dimensions
length = 0.333015
width = 0.908225
height = 0.006055
cutout_size = 0.090822

# Create the main rectangular block, centered on (0,0,0)
result = cq.Workplane('XY').box(length, width, height)

# Calculate positions of the centers of the square cutouts (from the center of the block)
x_offset = (length / 2) - (cutout_size / 2)
y_offset = (width / 2) - (cutout_size / 2)

# List of (x, y) positions for each cutout (corners)
cutout_centers = [
    ( x_offset,  y_offset),  # Top Right
    ( x_offset, -y_offset),  # Bottom Right
    (-x_offset,  y_offset),  # Top Left
    (-x_offset, -y_offset)   # Bottom Left
]

# Cut square holes at each corner, through the full height
for (x, y) in cutout_centers:
    result = result.faces('>Z').workplane(origin=(x, y, height/2)).rect(cutout_size, cutout_size).cutBlind(-height)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
