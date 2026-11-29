import cadquery as cq

# Dimensions
d_length = 0.333015
d_width = 0.908225
d_height = 0.006055
cutout_size = 0.090822

# Create the main rectangular block
result = cq.Workplane('XY').box(d_length, d_width, d_height)

# Calculate positions of the cutout centers relative to the part's center
x_offset = (d_length / 2) - (cutout_size / 2)
y_offset = (d_width / 2) - (cutout_size / 2)

# Define the corner positions
corner_positions = [
    ( x_offset,  y_offset),  # Top Right
    ( x_offset, -y_offset),  # Bottom Right
    (-x_offset,  y_offset),  # Top Left
    (-x_offset, -y_offset)   # Bottom Left
]

# Cut the square holes at each corner (full depth)
for (x, y) in corner_positions:
    result = result.faces('>Z').workplane(origin=(x, y, d_height/2)).rect(cutout_size, cutout_size).cutBlind(-d_height)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
