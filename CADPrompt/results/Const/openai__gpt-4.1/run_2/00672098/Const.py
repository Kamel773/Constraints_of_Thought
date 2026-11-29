import cadquery as cq

# Step 1: Define base dimensions
length = 0.337772
width = 0.75
height = 0.021792

# Step 3: Define cutout margins and dimensions
margin = 0.01816
cutout_length = length - 2 * margin  # Margins left and right
cutout_width = width - margin        # Margin only at the top (for the 'U')
cutout_height = height

# Step 6: Extrusion depth (thickness of the object), small positive value
epsilon = 0.005  # Example small thickness, can be adjusted as needed

# Step 2: Create the base box, centered at origin
base = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, True))
)

# Step 4: Position the cutout rectangle so its bottom is flush with the base's bottom, centered in X
# The base's bottom Z is at -height/2, so cutout should start at -height/2
# The cutout's center Z is at (-height/2) + cutout_height/2 = 0
cutout_center_z = -height/2 + cutout_height/2  # This is 0, so no need to move in Z
# In Y, the base is centered at 0. The cutout is centered. Its top must leave a margin, so its center Y is
# Y_center = 0
# Thus, no Y translation needed.
cutout = (
    cq.Workplane("XY")
    .center(0, 0)
    .box(cutout_length, cutout_width, cutout_height, centered=(True, True, False))
    .translate((0, -(margin/2), -height/2))  # Move cutout down to be flush with base's bottom, shift Y so top margin is correct
)

# Step 5: Subtract the cutout from the base
u_shape = base.cut(cutout)

# Step 6: Extrude the U-shaped profile by epsilon
# Since our shape is already a 3D solid (height=thickness), we can simply export it
u_shape.val().exportStl("Const.stl")