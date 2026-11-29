
import cadquery as cq

# Base rectangle dimensions
length = 0.9375  # X direction
width = 1.5     # Y direction
height = 0.375  # Z direction

# L-shape dimensions
l_arm_length = 0.234375      # short arm (X direction)
l_arm_height = 0.328125      # height/thickness of L (Y direction)
l_long_arm_length = length   # long arm uses base length
l_thickness = 0.234375       # thickness of arms (assuming same as short arm)
l_extrude_height = 0.375     # extrude same as base block height for visibility

# Create base block, centered on XY
base = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Create L-shape as a 2D sketch
l_shape = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(l_arm_length, 0)
    .lineTo(l_arm_length, l_arm_height)
    .lineTo(l_long_arm_length, l_arm_height)
    .lineTo(l_long_arm_length, l_arm_height + l_thickness)
    .lineTo(0, l_arm_height + l_thickness)
    .close()
)

# Extrude the L-shape
l_block = (
    l_shape
    .workplane(offset=height)
    .extrude(l_extrude_height)
)

# Align L-shape to top front-left corner of base rectangle
# Since base is centered on XY, its minimum X = -length/2, minimum Y = -width/2
# Move L-shape so its (0,0) is at (-length/2, -width/2)
l_block = l_block.translate((-length/2, -width/2, 0))

# Combine base and L-shape
model = base.union(l_block)

# Center the model vertically by translating it by +height/2 in Z
model = model.translate((0, 0, height/2))

# Export as STL
model.val().exportStl("CoT_RS.stl")
