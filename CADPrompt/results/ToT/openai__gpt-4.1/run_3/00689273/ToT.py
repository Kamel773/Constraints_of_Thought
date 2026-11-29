import cadquery as cq

# Parameters
diameter = 0.651607  # Cylinder diameter
cyl_height = 0.325804  # Cylinder height

block_width = 0.201998  # Rectangle width (narrow)
block_height = 0.065161  # Rectangle height (very short)
block_length = 0.839006  # Rectangle length (longer than cylinder diameter)

# Build main cylinder
whistle = cq.Workplane("XY").circle(diameter/2).extrude(cyl_height)

# Positioning for the block
# The block should be centered along X (left/right),
# centered along Y (front/back), and sit on top of the cylinder with a slight margin up
block_z = cyl_height + block_height/2 + 0.01  # Slightly raised (0.01 units)

# Block starts at the top of the cylinder, extrudes outwards from one side (the 'top' sector)
# We'll position the block so its back edge is flush with the cylinder's side.
block_offset_y = (diameter/2)  # Push the block outward from the center to sit on top sector
block_offset_y += block_length/2 - (diameter/2)  # Ensure block extends outward more than the cylinder

block = (
    cq.Workplane("XY")
    .box(block_width, block_length, block_height, centered=(True, True, True))
    .translate((0, block_offset_y, block_z))
)

# Combine the cylinder and the block
result = whistle.union(block)

# Export to STL
result.val().exportStl("ToT.stl")