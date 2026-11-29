import cadquery as cq

# Step 1: Sketch base rectangle
length = 1.0
width = 0.1
height = 1.25

result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Create and cut hole
hole_length = 0.5
hole_width = width  # 0.1
hole_height = 0.075
hole_bottom_padding = 0.25

# Calculate hole's Z position for bottom padding
hole_z = hole_bottom_padding + hole_height / 2

# Sketch and extrude the hole as a separate solid
hole = (
    cq.Workplane("XY")
    .center(0, 0)
    .transformed(offset=(0, 0, hole_z))
    .rect(hole_length, hole_width)
    .extrude(hole_height)
)

# Cut the hole from the main body
solid = result.cut(hole)

# Step 3: Translate for better visualization
solid = solid.translate((0, 0, 0.5))

# Export as STL
solid.val().exportStl("MCTS.stl")