import cadquery as cq

# Parameters
block_length = 0.990099
block_width = 0.415842
block_height = 0.990099
hole_diameter = 0.471867
pipe_outer_diameter = 0.517113
pipe_height = 0.334158
translate_vec = (0, -0.207921, 0.025308)

# 1. Create the block
result = (
    cq.Workplane("XY")
    .box(block_length, block_width, block_height, centered=(True, True, False))
)

# 2. Cut the hole in the center of the top face
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_diameter)
)

# 3. Create the hollow pipe as an annulus and extrude it upwards
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .circle(pipe_outer_diameter/2)
    .circle(hole_diameter/2)
    .extrude(pipe_height)
)

# 4. Translate the whole assembly
result = result.translate(translate_vec)

# 5. Export to STL
result.val().exportStl("MCTS_with_Const.stl")
