from cadquery import cq

# Step 1: Sketch two concentric circles
inner_circle = cq.Workplane('XY').circle(0.35124).extrude(0.75)
outer_circle = cq.Workplane('XY').circle(0.4125).extrude(0.01125)

# Step 2: Extrude the larger circle as a negative extrusion and the smaller circle as a positive extrusion
pipe = inner_circle - outer_circle

# Step 3: Align the positive extrusion of the inner circle with the negative extrusion of the outer circle
cq.Workplane('XY').add(pipe).val().exportStl("MCTS.stl")