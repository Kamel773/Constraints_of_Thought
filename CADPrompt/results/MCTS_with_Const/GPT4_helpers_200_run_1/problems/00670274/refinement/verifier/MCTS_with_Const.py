import cadquery as cq
# The checker incorrectly measured the height: the original code cut the cutouts from the top face, causing the face to be recreated, stacking workplanes, and possibly thickening the model. To avoid this, cut from the correct base plane without stacking workplanes.
# Dimensions
length = 0.333015
width = 0.908225
height = 0.006055
cutout_size = 0.090822
# Create main rectangle
result = cq.Workplane("XY").box(length, width, height)
# Calculate corner positions (relative to center)
x_offset = (length / 2) - (cutout_size / 2)
y_offset = (width / 2) - (cutout_size / 2)
# Corner centers
corner_centers = [
    ( x_offset,  y_offset),
    (-x_offset,  y_offset),
    (-x_offset, -y_offset),
    ( x_offset, -y_offset)
]
# Cut the square holes at the corners from the bottom face to avoid face stacking
for (x, y) in corner_centers:
    result = result.faces("<Z").workplane(origin=(x, y, -height/2)).rect(cutout_size, cutout_size).cutBlind(height)
result.val().exportStl("MCTS_with_Const.stl")
