import cadquery as cq

# Dimensions for the base rectangle
length = 0.00875      # X direction
width = 0.74801       # Y direction
height = 0.03125      # Z direction

# Dimensions for the cutout
cutout_width = 0.1625     # X direction (along length)
cutout_height = 0.0125    # Y direction (along width)
cutout_offset = 0.01875   # Offset from the left edge (X direction)

# Start a new CadQuery workplane
result = (
    cq.Workplane("XY")
    # Step 1: Sketch the base rectangle (centered at origin)
    .rect(length, width)
    # Step 2: Extrude the rectangle to form the solid
    .extrude(height)
)

# Step 3: Cutout - Positioning:
# The base is centered at (0, 0), so its minimum X = -length/2
# The cutout's left edge is offset by cutout_offset from the left edge
# Cutout center X = -length/2 + cutout_offset + cutout_width/2
# Cutout is aligned with the bottom edge (Y = -width/2 + cutout_height/2)

cutout_center_x = -length/2 + cutout_offset + cutout_width/2
cutout_center_y = -width/2 + cutout_height/2

result = (
    result
    .faces('>Z').workplane(origin=(0,0,height))
    .transformed(offset=(0,0,-height))  # Move to the bottom face
    .workplane(offset=0)
    .center(cutout_center_x, cutout_center_y)
    .rect(cutout_width, cutout_height)
    .cutBlind(-height)
)

# Export as STL
result.val().exportStl("MCTS.stl")