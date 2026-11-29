import cadquery as cq

# Dimensions
length = 0.337772  # overall length (X direction)
width = 0.75       # overall width (Y direction)
height = 0.021792  # thickness (Z direction)
margin = 0.01816   # margin on sides and top for inner cut

# Step 1: Sketch the base rectangle
u_shape = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Cut the inner rectangle to leave a U-shaped profile
# The inner rectangle is centered, and leaves margin on left, right, and top
inner_length = length - 2 * margin  # Margin on both X sides
inner_width = width - margin        # Margin only at top (high Y) edge

# The cut must start at the top edge (Y positive), leaving the margin,
# and go all the way to the bottom (Y negative), meaning the U open to bottom
# But the margin is only on the sides and the top; the bottom is open
# So the inner rectangle starts at Y = -width/2 and extends up to Y = width/2 - margin
cut_center_y = ((width/2 - margin/2) - width/2) + (width - margin)/2  # Centered appropriately

# Instead, we'll just position the inner rectangle so its bottom is flush with the base bottom
u_shape = (
    u_shape.faces(">Z") # Select top face
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=(0, -(margin/2), 0)) # Shift so bottom of cut is at Y = -width/2
    .rect(inner_length, inner_width)
    .cutBlind(-height)
)

# Export to STL
u_shape.val().exportStl("MCTS.stl")