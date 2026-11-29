import cadquery as cq
# Step 1: Create the square block
block_length = 0.990099
block_width = 0.415842
block_height = 0.990099
result = cq.Workplane("XY").rect(block_length, block_width).extrude(block_height)
# Step 2: Cut the centered hole
hole_diameter = 0.471867
result = result.faces(">Z").workplane(centerOption="CenterOfMass").hole(hole_diameter, depth=block_height)
# Step 3: Add hollow pipe (annulus)
pipe_outer_diameter = 0.517113
pipe_inner_diameter = 0.471867
pipe_height = 0.334158
annulus = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .center(0, 0)
    .circle(pipe_outer_diameter/2)
    .circle(pipe_inner_diameter/2)
    .extrude(pipe_height)
)
result = result.union(annulus)
# Step 4: Translate the assembly
result = result.translate((0, -0.207921, 0.025308))
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")