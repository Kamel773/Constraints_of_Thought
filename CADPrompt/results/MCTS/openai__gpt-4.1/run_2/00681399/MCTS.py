import cadquery as cq

# Dimensions
block_length = 0.990099
block_width = 0.415842
block_height = 0.990099
hole_diameter = 0.471867
pipe_outer_diameter = 0.517113
pipe_height = 0.334158

# 1. Create the square block
result = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

# 2. Cut the central hole through the block (from top face)
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_diameter, block_height)
)

# 3. Create the annular pipe on top
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .circle(pipe_outer_diameter / 2)
    .circle(hole_diameter / 2)
    .extrude(pipe_height)
)

# 4. Translate the assembly as specified
result = result.translate((0, -0.207921, 0.025308))

# Export to STL
result.val().exportStl("MCTS.stl")