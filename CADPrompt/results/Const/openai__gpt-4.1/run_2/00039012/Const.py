import cadquery as cq

# Step 1: Define parameters (all measurements in inches)
inner_diameter = 0.70248
outer_diameter = 0.825
pipe_height = 0.75
flange_height = 0.01125

# Step 2: Create the inner cylinder (pipe outer wall)
pipe_outer = (
    cq.Workplane('XY')
    .circle(outer_diameter / 2)
    .extrude(pipe_height)
)

# Step 3: Create the flange as a thin disk at the base
flange = (
    cq.Workplane('XY')
    .circle(outer_diameter / 2)
    .extrude(flange_height)
)

# Step 4: Combine the pipe outer wall and flange
pipe_blank = pipe_outer.union(flange)

# Step 5: Hollow out the pipe by removing the inner cylinder
# The inner hollow starts at the base (z=0) and extends full height
pipe_hollow = (
    cq.Workplane('XY')
    .circle(inner_diameter / 2)
    .extrude(pipe_height)
)

final_pipe = pipe_blank.cut(pipe_hollow)

# Export the result as STL
final_pipe.val().exportStl("Const.stl")