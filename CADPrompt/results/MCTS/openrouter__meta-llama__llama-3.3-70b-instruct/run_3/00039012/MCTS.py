from cadquery import cq

# Step 1: Sketch two concentric circles
inner_circle = cq.Workplane("XY").circle(0.35124).extrude(0.75)
outer_circle = cq.Workplane("XY").circle(0.4125).extrude(-0.01125)

# Step 2 & 3: Combine the extrusions to create the hollow pipe with a thin flange
pipe = inner_circle.cut(outer_circle)

# Step 4: The positioning is implicitly handled by CadQuery's coordinate system
#         We don't need to explicitly position the flange as it's already at the base

# Export the result as an STL file
pipe.val().exportStl("MCTS.stl")