import cadquery as cq

# Dimensions
base_length = 0.75
base_width = 0.5
step_height = 0.25
step_reduction = 0.25
n_steps = 3
extrude_depth = 0.25

# Calculate step lengths
top_lengths = [base_length - i * step_reduction for i in range(n_steps)]

# Starting at (0,0) as the bottom left of the base step
# We'll build the side profile as a polyline
pts = []

# Bottom left
pts.append((0, 0))

# Bottom right of base
pts.append((top_lengths[0], 0))

# Top right of first step
pts.append((top_lengths[0], step_height))

# Top right of second step
pts.append((top_lengths[1], step_height))
pts.append((top_lengths[1], 2*step_height))

# Top right of third step
pts.append((top_lengths[2], 2*step_height))
pts.append((top_lengths[2], 3*step_height))

# Top left of third step
pts.append((0, 3*step_height))

# Close along left side (down)
pts.append((0, 0))

# Create the 2D profile
profile = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(base_width)
)

# The extrusion is along +Z (the CadQuery default for .extrude), but we want the width to be along Y
# So, we'll extrude along Y, by using .extrude(base_width, both=False, axis=(0,1,0))
# Actually, by default extrude is along Z, so let's rotate the profile to extrude along Y
# Instead, let's sketch on XZ and extrude along Y

# Re-do the profile on XZ:
pts_xz = [(x, z) for (x, z) in pts]

pedestal = (
    cq.Workplane("XZ")
    .polyline(pts_xz)
    .close()
    .extrude(base_width)
)

# Now extrude along Y by base_width, so the model's width is along Y.
# Now, extrude the shape by 0.25 units (extrude_depth) along Z to get the full 3D object.
# But we've already created the entire 3D object; the side profile is extruded along width.
# Actually, the steps are in X and Z, and width is Y.
# Therefore, the shape is correct.

# Now translate to the required position
pedestal = pedestal.translate((0.375, -0.25, -0.020659))

# Export
pedestal.val().exportStl("MCTS.stl")