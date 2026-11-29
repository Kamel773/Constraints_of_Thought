import cadquery as cq
# Step 1: Create the main pipe body (outer cylinder for the flange)
pipe_outer = cq.Workplane("XY").circle(0.825/2).extrude(0.01125)
# Step 2: Add the pipe wall (inner cylinder above the flange)
pipe_body = cq.Workplane("XY").circle(0.70248/2).extrude(0.75)
pipe = pipe_outer.union(pipe_body)
# Step 3: Hollow out the pipe
pipe = pipe.cut(
    cq.Workplane("XY").circle(0.70248/2).extrude(0.75)
)
pipe.val().exportStl("MCTS_with_CoT.stl")