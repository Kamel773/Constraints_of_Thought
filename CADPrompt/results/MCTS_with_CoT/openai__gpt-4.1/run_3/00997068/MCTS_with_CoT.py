import cadquery as cq

# Base rectangle dimensions
length = 0.00875
width = 0.74801
height = 0.03125

# Cutout dimensions and position
cutout_width = 0.1625
cutout_height = 0.0125
cutout_offset_left = 0.01875
cutout_offset_bottom = 0  # Bottom aligned

# Create base rectangle (centered at origin)
base = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)

# Calculate center of cutout rectangle for positioning on the bottom face
# Base is centered at (0,0), bottom face is at z=0
base_min_x = -length / 2
base_min_y = -width / 2
cutout_center_x = base_min_x + cutout_offset_left + cutout_width / 2
cutout_center_y = base_min_y + cutout_offset_bottom + cutout_height / 2

# Cutout sketch on the bottom face
result = (
    base
    .faces('>Z').workplane(offset=-height)  # Select bottom face at z=0
    .center(cutout_center_x, cutout_center_y)
    .rect(cutout_width, cutout_height)
    .cutBlind(height)
)

result.val().exportStl("MCTS_with_CoT.stl")