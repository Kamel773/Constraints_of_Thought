import cadquery as cq
# The checker reported the height is 3x too large (0.018183 vs 0.006055). This is because box() uses the center as the reference and the cutBlind() for the cutouts is applied from the top face, so the cuts were being stacked. To ensure the correct height and cuts, we will:
# - Make the base rectangle with the correct height.
# - Place each cutout precisely at each corner, on the top face, and cut downward exactly the rectangle's height.
# Dimensions
length = 0.333015
width = 0.908225
height = 0.006055
cutout_size = 0.090822
cutout_depth = height
# Create main rectangle solid
result = cq.Workplane('XY').box(length, width, height)
# Calculate corner positions (relative to center)
x_half = length / 2
y_half = width / 2
cutout_offset_x = x_half - cutout_size / 2
cutout_offset_y = y_half - cutout_size / 2
# For each corner, create a cutout
for x_sign in [+1, -1]:
    for y_sign in [+1, -1]:
        xpos = x_sign * cutout_offset_x
        ypos = y_sign * cutout_offset_y
        # Select the top face, move to corner, cut down
        result = result.faces('>Z').workplane(origin=(xpos, ypos, 0)).rect(cutout_size, cutout_size).cutBlind(-cutout_depth)
result.val().exportStl("MCTS_with_Const.stl")
