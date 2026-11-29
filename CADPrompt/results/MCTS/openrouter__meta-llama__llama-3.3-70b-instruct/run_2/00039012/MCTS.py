from cadquery import cq

# Step 1: Sketch two concentric circles
inner_circle = cq.Workplane("XY").circle(0.35124).extrude(0.75)
outer_circle = cq.Workplane("XY").circle(0.4125).extrude(-0.01125)

# Step 2: Combine the inner and outer circles to form the hollow pipe
pipe = inner_circle.cut(outer_circle)

# Step 3: The positioning is implicit in the extrusion directions and orders
result = pipe

# Export the result as an STL file
result.val().exportStl("MCTS.stl")