from cadquery import cq

# Create a short, wide cylinder.
width = 0.325804
height = 0.325804
diameter = 0.651607
radius = diameter / 2
cylinder = cq.Workplane('XY').circle(radius).extrude(height)

# Define the dimensions of the rectangular block.
block_width = 0.201998
block_height = 0.065161
block_length = 0.839006

# Position the rectangular block on the cylinder's curved surface.
block = cq.Workplane('XY').rect(block_width, block_length).extrude(block_height)
positioned_block = block.translate((0, 0.05, height + 0.1))

# Combine the cylinder and the positioned rectangular block.
whistle_object = cylinder.union(positioned_block)

# Export the whistle object as an STL file.
whistle_object.val().exportStl("Const.stl")