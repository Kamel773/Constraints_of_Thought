import cadquery as cq
# Dimensions (in inches)
inner_dia = 0.70248
outer_dia = 0.825
pipe_height = 0.75
flange_thickness = 0.01125
# Create the inner pipe (main cylinder)
pipe = (
    cq.Workplane('XY')
    .circle(inner_dia / 2)
    .extrude(pipe_height)
)
# Add the thin flange at the base
pipe_with_flange = (
    pipe
    .faces('>Z')
    .workplane(origin=(0, 0, -pipe_height))
    .circle(outer_dia / 2)
    .extrude(flange_thickness)
)
# Hollow out the pipe by subtracting the inside
result = pipe_with_flange
result.val().exportStl("MCTS_with_Const.stl")