import cadquery as cq

# Dimensions
base_length = 0.337772  # X direction
base_width = 0.75       # Y direction
base_height = 0.021792  # Z direction
margin = 0.01816        # Margin on sides and top
extrude_height = 0.005  # Small extrusion height for the U-shape

# Calculate inner cut dimensions
inner_length = base_length - 2 * margin  # X direction
inner_width = base_width - margin        # Y direction (margin only at top)

# Create the base box
base = cq.Workplane("XY").box(base_length, base_width, base_height)

# Position the inner cutout so that it leaves a margin on both sides and at the top
# The cutout starts flush with the bottom (y = -base_width/2), and leaves 'margin' at left (x = -base_length/2 + margin), right, and top (y = +base_width/2 - margin)
cutout = (
    cq.Workplane("XY")
    .transformed(offset=(0, (margin/2), 0))  # shift cutout upward so margin at top
    .rect(inner_length, inner_width)
    .extrude(base_height + 1e-3)  # ensure it cuts fully through base
)

# Subtract the cutout from the base to get the U-shape
u_shape = base.cut(cutout)

# Extrude the U-shape sketch by a small amount to add thickness
# We'll project the U-shape base to the XY plane and extrude upward
u_sketch = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .rect(inner_length, inner_width, forConstruction=False)
    .consolidateWires().toPending()
    .extrude(extrude_height)
)

# Combine the base and the extruded U-shape (if needed)
result = u_shape.union(u_sketch)

# Export as STL
result.val().exportStl("CoT_RS.stl")
