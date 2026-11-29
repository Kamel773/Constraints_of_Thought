import cadquery as cq
# Step 1: Create square sketch
length = 0.990099
width = 0.415842
block = cq.Workplane('XY').rect(length, width).extrude(0.990099)
# Step 2: Top face for further operations
block_top = block.faces('>Z')
# Step 3: Cut central hole
hole_dia = 0.471867
block = block_top.workplane().hole(hole_dia)
# Step 4: Sketch annulus for pipe
outer_dia = 0.517113
pipe_height = 0.334158
pipe = block_top.workplane().center(0, 0).circle(outer_dia/2).circle(hole_dia/2).extrude(pipe_height)
# Step 5: Combine block and pipe
assembly = block.union(pipe)
# Step 6: Translate as specified
assembly = assembly.translate((0, -0.207921, 0.025308))
# Step 7: Export
assembly.val().exportStl("MCTS_with_CoT.stl")