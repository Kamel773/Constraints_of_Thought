import cadquery as cq

# Dimensions
base_length = 0.9375      # X axis
base_width = 1.5         # Y axis
base_height = 0.375      # Z axis

l_arm1_length = 0.234375 # Short arm of L along X
l_arm1_height = 0.328125 # Short arm of L along Y
l_arm2_length = base_length # Long arm of L along X
l_arm_thickness = 0.234375 # L arms' thickness (use short arm's width)
l_block_height = 0.328125 # Height of L extrusion (use short arm's height)

# Start with base rectangle
result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Create the L-shape profile as a wire (sketch)
l_profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(l_arm1_length, 0)
    .lineTo(l_arm1_length, l_arm_thickness)
    .lineTo(l_arm2_length, l_arm_thickness)
    .lineTo(l_arm2_length, l_arm1_height)
    .lineTo(0, l_arm1_height)
    .close()
)

# Position the L profile on the top face at minX, minY of the base
# Extrude the L-shape upwards
l_block = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .center(-base_length/2, -base_width/2)
    .sketch()
    .polygon([
        (0,0),
        (l_arm1_length,0),
        (l_arm1_length,l_arm_thickness),
        (l_arm2_length,l_arm_thickness),
        (l_arm2_length,l_arm1_height),
        (0,l_arm1_height)
    ])  # <-- Removed 'close' parameter
    .finalize()
    .extrude(l_block_height)
)

# Center entire structure vertically by translating +base_height/2 in Z
final = l_block.translate((0, 0, base_height/2))

# Export as STL
final.val().exportStl("MCTS.stl")