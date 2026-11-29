import cadquery as cq

# Dimensions in inches
inner_dia = 0.70248
outer_dia = 0.825
pipe_height = 0.75
flange_height = 0.01125

# Step 1: Create the inner cylinder (pipe body)
pipe = cq.Workplane('XY').circle(inner_dia / 2).extrude(pipe_height)

# Step 3: Create the flange as a thin disk at the base
flange = cq.Workplane('XY').circle(outer_dia / 2).extrude(flange_height)

# Hollow the flange to match the inner pipe (make it a ring)
flange = flange.cut(cq.Workplane('XY').circle(inner_dia / 2).extrude(flange_height))

# Step 2: Combine flange and pipe (flange at base)
result = flange.union(pipe)

result.val().exportStl("MCTS_with_CoT.stl")