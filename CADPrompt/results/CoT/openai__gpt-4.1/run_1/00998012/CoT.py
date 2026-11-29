import cadquery as cq

# Base block dimensions
base_length = 0.9375
base_width = 1.5
base_height = 0.375

# L-shape arm dimensions
l_arm1_length = 0.234375  # Short arm (width)
l_arm1_height = 0.328125  # Height of L extrude
l_arm2_length = base_length  # Long arm uses base rectangle length

# Create base block, centered at (0,0,0)
base = (
    cq.Workplane('XY')
    .box(base_length, base_width, base_height, centered=(True, True, False))
)

# Create the L-shaped sketch on top of the base block
l_sketch = (
    cq.Workplane('XY')
    .moveTo(-base_length/2, base_width/2)  # Move to the top-left corner
    .workplane(offset=base_height)         # On top of base block
    .moveTo(0, 0)
    # Draw the L profile
    .line(l_arm2_length, 0)                        # Long horizontal arm (right)
    .line(0, -l_arm1_height)                       # Down short vertical
    .line(-l_arm2_length + l_arm1_length, 0)       # Left (back), leaving width of short arm
    .line(0, -l_arm1_height)                       # Down further
    .line(-l_arm1_length, 0)                       # Left short horizontal
    .line(0, l_arm1_height * 2)                    # Up to start
    .close()
)

# Extrude the L-shape
l_block = l_sketch.extrude(l_arm1_length)

# Combine base and L-shape
result = base.union(l_block)

# Center vertically by translating up by half the base height
result = result.translate((0, 0, base_height/2))

# Export as STL
result.val().exportStl("CoT.stl")
