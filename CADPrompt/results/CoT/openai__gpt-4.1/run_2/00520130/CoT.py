import cadquery as cq

# Main rectangle dimensions
length = 1.05
width = 0.375
height = 0.9

# Groove rectangle dimensions
groove_length = 0.6
groove_width = 0.15

# Create the main rectangle block
main_rect = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate positions for left and right groove rectangles
x_offset = (length / 2) - (groove_length / 2)
y_pos = 0  # Centered along Y
z_pos = 0  # Start at base

# Left groove (on -X side)
left_groove = (
    cq.Workplane("XY")
    .workplane(offset=0)  # On base
    .center(-x_offset, 0)
    .rect(groove_length, groove_width)
    .extrude(-height)  # Extrude in the negative Z-direction (opposite to main block)
)

# Right groove (on +X side)
right_groove = (
    cq.Workplane("XY")
    .workplane(offset=0)
    .center(x_offset, 0)
    .rect(groove_length, groove_width)
    .extrude(-height)
)

# Combine all parts together
result = main_rect.union(left_groove).union(right_groove)

# Export as STL
result.val().exportStl("CoT.stl")
