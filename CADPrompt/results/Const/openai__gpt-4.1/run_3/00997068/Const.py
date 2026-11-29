import cadquery as cq

# Step 1: Define base rectangle dimensions
length = 0.0875  # X-axis (Corrected from 0.00875)
width = 0.74801   # Y-axis
height = 0.03125  # Z-axis

# Step 3: Define cutout rectangle dimensions
cutout_width = 0.021875   # Along X (Corrected to exactly 1/4 of length)
cutout_height = 0.0125  # Along Y (vertical in the sketch, but for extrusion it's Z)

# Step 4: Positioning parameters for the cutout
cutout_left_offset = 0.01875  # Offset from the left (along X)
cutout_bottom_offset = 0.0     # Aligned with base bottom (along Y)

# Step 5: Validate cutout width is about 1/4th the length
assert abs(cutout_width - (length / 4)) < 0.01 * length, "Cutout width is not within 1% of a quarter of the base length."

# Step 1 & 2: Create base solid
base = (
    cq.Workplane("XY")
    .rect(length, width, centered=False)
    .extrude(height)
)

# Step 3, 4: Create the cutout solid
# The cutout is on the bottom face (Z=0), offset from left (X=0) and bottom (Y=0)
cutout = (
    cq.Workplane("XY")
    .transformed(offset=(cutout_left_offset, cutout_bottom_offset, 0))
    .rect(cutout_width, cutout_height, centered=False)
    .extrude(height)
)

# Step 6: Subtract the cutout from the base
result = base.cut(cutout)

# Export the result
result.val().exportStl("Const.stl")