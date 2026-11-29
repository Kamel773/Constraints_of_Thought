import cadquery as cq

# Dimensions
base_length = 0.337772
base_width = 0.75
base_height = 0.021792
margin = 0.01816
extrude_amount = 0.021792  # Extrude by the same as base height for a solid U

# Create base
base = cq.Workplane("XY").box(base_length, base_width, base_height, centered=(True, True, False))

# Dimensions for the cutout
cutout_length = base_length - 2 * margin
cutout_width = base_width - margin  # margin only at the top (width direction)

# Position of the cutout: centered in X, shifted in Y to leave margin at the top
cutout_center_y = -(base_width/2 - margin - cutout_width/2)

# Subtract inner rectangle to make the U shape
u_shape = base.cut(
    cq.Workplane("XY")
    .center(0, cutout_center_y)
    .box(cutout_length, cutout_width, base_height + 1e-3, centered=(True, True, False))
)

# Save the output correctly
# No further extrusion is needed - base already has thickness
# The cut() operation is a solid operation; further extrusion would require a wire/face, not a solid.

result = u_shape

# Export as STL
result.val().exportStl("CoT.stl")
