import cadquery as cq

# Step 1: Sketch the base rectangle (0.75 x 0.5) on the XY plane
base = (
    cq.Workplane("XY")
    .rect(0.75, 0.5)
    .extrude(0.75)  # Step 2: Extrude to height 0.75
)

# Step 3: Sketch the cutout rectangle (0.25 x 0.5) on the top face, centered along width and aligned to the top edge
# The cutout should be centered in width (Y), and its back edge flush with the block's top (X=+0.75/2)

# The center of the cutout rectangle is at:
# X = 0.75/2 - 0.25/2 = 0.25 (from block center, positive X direction)
# Y = 0 (centered)
cutout_center_x = 0.75 / 2 - 0.25 / 2  # = 0.25
cutout_center_y = 0

result = (
    base
    .faces(">Z")
    .workplane()  # Default is centerOption="center"
    .center(cutout_center_x, cutout_center_y)
    .rect(0.25, 0.5)
    .cutBlind(-0.25)
)

# Export as STL
result.val().exportStl("MCTS.stl")