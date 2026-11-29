import cadquery as cq

# Step 1: Create base rectangle sketch
base_length = 0.75
base_width = 0.5
base_height = 0.75

# Step 2: Extrude the base rectangle to form the main block
base_block = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Step 3: Define cutout rectangle dimensions
cutout_length = 0.25
cutout_height = 0.5  # The vertical dimension of the cutout
cutout_depth = 0.25  # The thickness to cut downwards

# Step 4: Position cutout rectangle centered horizontally, aligned with top face
delta_x = (base_length - cutout_length) / 2  # Centered on X
# Y is already full width (0.5), so aligned

# The cutout's center Y is 0 (since the cutout spans the full width)
# The cutout should start at the top face (Z = base_height)

result = (
    base_block
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .center(0, 0)  # Centered on X, Y
    .rect(cutout_length, cutout_height)
    .extrude(-cutout_depth)
)

# Export the result
result.val().exportStl("Const.stl")