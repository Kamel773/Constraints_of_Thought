import cadquery as cq
# Step 1: Draw inner circle (pipe ID)
pipe_inner = cq.Workplane("XY").circle(0.70248/2)
# Step 2: Extrude inner circle to form pipe body
pipe_body = pipe_inner.extrude(0.75)
# Step 3: Draw outer circle (flange OD) at base
flange = cq.Workplane("XY").circle(0.825/2).extrude(0.01125)
# Subtract pipe inner from flange to make flange hollow
flange = flange.cut(cq.Workplane("XY").circle(0.70248/2).extrude(0.01125))
# Combine flange and pipe body
result = flange.union(pipe_body)
result.val().exportStl("MCTS_with_CoT.stl")