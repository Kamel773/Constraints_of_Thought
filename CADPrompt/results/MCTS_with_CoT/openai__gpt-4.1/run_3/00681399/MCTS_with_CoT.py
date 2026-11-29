import cadquery as cq
# Step 1: Create the rectangle sketch (block base)
length = 0.990099
width = 0.415842
height = 0.990099
block = cq.Workplane("XY").rect(length, width).extrude(height)
# Step 2: Sketch and cut the hole on the top face
hole_dia = 0.471867
block = block.faces("+Z").workplane().hole(hole_dia)
# Step 3: Sketch annulus (pipe wall) on the same surface
outer_dia = 0.517113
pipe_height = 0.334158
pipe = (
    block.faces("+Z").workplane()
    .center(0, 0)
    .circle(outer_dia / 2)
    .circle(hole_dia / 2)
    .extrude(pipe_height)
)
# Combine block and hollow pipe
result = block.union(pipe)
# Step 4: Translate the entire assembly
result = result.translate((0, -0.207921, 0.025308))
# Export to STL
result.val().exportStl("MCTS_with_CoT.stl")