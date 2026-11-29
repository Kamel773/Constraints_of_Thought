import cadquery as cq
# Step 1: Create the square block
length = 0.990099
width = 0.415842
height = 0.990099
block = cq.Workplane('XY').box(length, width, height)
# Step 2: Cut the central hole
hole_dia = 0.471867
block = block.faces('>Z').workplane(centerOption='CenterOfBoundBox').hole(hole_dia)
# Step 3: Create the annular (pipe) feature
outer_dia = 0.517113
pipe_height = 0.334158
annulus = (
    cq.Workplane('XY')
    .workplane(offset=height)
    .center(0,0)
    .circle(outer_dia/2)
    .circle(hole_dia/2)
    .extrude(pipe_height)
)
# Combine the block and the pipe
result = block.union(annulus)
# Step 4: Translate the assembly
result = result.translate((0, -0.207921, 0.025308))
# Export to STL
result.val().exportStl("MCTS_with_CoT.stl")