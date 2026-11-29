import cadquery as cq

# Step 1: Create the main rectangular plate
length = 0.231564
width = 0.028954
height = 0.926255

plate = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Define the hole dimensions (1/4th the length and height of the main plate)
hole_length = 0.12897  # As per CoT, not precisely 1/4th but as specified
hole_height = 0.479215

# Step 3: Position the smaller rectangle for the hole
# The hole is to be placed on the bottom face, with a gap of 0.005463 units from the bottom edge.
# Aligned left and right with the plate.
gap = 0.005463

# The plate's bottom face is at Z=0. The bottom edge of the plate is at Y = -width/2
# The bottom edge of the hole will be at Y = -width/2 + gap (since aligned left and right, so full width, but for length, just use the same as plate)

# Since the hole is a rectangle with its 'length' in X and 'hole_height' in Y,
# we need to center it in X (to align with plate), and place in Y so the bottom edge has the specified gap.

# The center Y-position for the hole rectangle:
hole_center_y = (-width/2) + gap + hole_height/2
hole_center_x = 0  # centered in X

# Step 4: Cut the rectangular hole through the plate
result = (
    plate.faces('>Z')
    .workplane(origin=(0, hole_center_y, height))
    .rect(hole_length, hole_height)
    .cutBlind(-height-1)  # Extrude more than the plate height to guarantee complete cut
)

# Step 5: Translate the entire part for placement
result = result.translate((-0.050509, -0.014477, 0.286873))

# Export the result
result.val().exportStl("Const.stl")