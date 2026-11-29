import cadquery as cq

# Dimensions
base_length = 0.337772  # X direction
base_width = 0.75       # Y direction
base_height = 0.021792  # Z direction
margin = 0.01816        # Margin on sides and top
extrude_amount = 0.01   # Small extrusion amount for the U shape

# Create the base
base = cq.Workplane("XY").box(base_length, base_width, base_height, centered=(True, True, False))

# Dimensions for the cutout
cutout_length = base_length - 2 * margin
cutout_width  = base_width - margin  # Only margin on the top, not bottom (open bottom for U)
cutout_height = base_height + 1e-3   # Slightly larger to ensure full cut

# Position for the cutout (centered in X, offset in Y to leave margin at top)
cutout_center_x = 0
cutout_center_y = (margin - (base_width / 2)) + (cutout_width / 2)
cutout_center_z = base_height / 2

# Cut the inner rectangle to form the U shape
u_shape = base.cut(
    cq.Workplane("XY")
      .transformed(offset=(cutout_center_x, cutout_center_y, cutout_center_z))
      .box(cutout_length, cutout_width, cutout_height, centered=(True, True, True))
)

# Extrude the U-shaped face upward by a small amount
u_shape = u_shape.faces("<Z").workplane().extrude(extrude_amount)

# Export to STL
u_shape.val().exportStl("ToT.stl")