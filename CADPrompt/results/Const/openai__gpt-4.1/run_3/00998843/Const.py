import cadquery as cq

# Parameters
base_length = 0.5
base_width = 0.75
base_height = 0.15
upper_length = 0.5
upper_width = 0.35
upper_height = 0.15
hole_diameter = 0.2

# Start with the base rectangle
result = (
    cq.Workplane('XY')
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Place the upper rectangle on top of the base, aligned such that its lower left corner coincides with the base's lower left corner
# The base is centered at (0, 0), so its lower left is at (-base_length/2, -base_width/2)
# The upper block's center should be at (-base_length/2 + upper_length/2, -base_width/2 + upper_width/2)
upper_block_center_x = -base_length/2 + upper_length/2
upper_block_center_y = -base_width/2 + upper_width/2

result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(upper_block_center_x, upper_block_center_y)
    .rect(upper_length, upper_width)
    .extrude(upper_height)
)

# The top face of the upper block is at z = base_height + upper_height
# The center of the upper block in x/y is at (upper_block_center_x, upper_block_center_y)
# Drill a hole through the entire object, centered on the upper block
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(0, 0)  # At center of upper block's top face
    .hole(hole_diameter, base_height + upper_height)  # Ensures it passes through both blocks
)

# Move the model so its center of mass is at the origin
from cadquery import Vector
cog = result.val().Center()
result = result.translate(-Vector(*cog))

# Export
result.val().exportStl("Const.stl")