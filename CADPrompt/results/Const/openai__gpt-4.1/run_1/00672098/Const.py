import cadquery as cq

# Step 1: Create the rectangular base
length = 0.337772
width = 0.75
height = 0.021792
margin = 0.01816
extrusion_height = 0.01  # Small extrusion for 3D form

# Create base
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Calculate inner rectangle (cutout) dimensions and position
inner_length = length - 2 * margin
inner_width = width - margin
# The cutout is centered on X, and shifted down on Y by margin/2 so its top is margin below the base's top.
cutout_center_y = (margin - width) / 2

# Step 3: Subtract the inner rectangle to form the U-shape
U_shape = (
    base.cut(
        cq.Workplane("XY")
        .center(0, cutout_center_y)
        .rect(inner_length, inner_width)
        .extrude(height + 1e-3)  # Extrude slightly more to fully cut through
    )
)

# Step 4: Extrude the U-shaped profile by a small amount (if needed, or already extruded)
# Since the base is already 3D, but if further extrusion is desired:
# For this case, we'll assume the base extrusion is the intended thickness.

# Save as STL
U_shape.val().exportStl("Const.stl")