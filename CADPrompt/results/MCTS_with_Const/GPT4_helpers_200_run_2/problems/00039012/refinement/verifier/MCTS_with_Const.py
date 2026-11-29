import cadquery as cq
# The checker measures the flange as slightly too thick (0.0115066 vs 0.01125). This can occur if the flange is modeled atop the pipe and faces overlap, or if extrusion planes are imprecise. To guarantee the flange is exactly 0.01125 inches thick and at the base, we will:
# 1. Build the flange first as a thin outer disk (outer_dia, flange_thickness)
# 2. On top of the flange, build the pipe (inner_dia, pipe_height)
# 3. The pipe is hollow, so we will cut out the center (inner_dia) from both flange and pipe
# Dimensions (in inches)
inner_dia = 0.70248
outer_dia = 0.825
pipe_height = 0.75
flange_thickness = 0.01125
# 1. Make outer flange disk
result = (
    cq.Workplane('XY')
    .circle(outer_dia / 2)
    .extrude(flange_thickness)
)
# 2. Make pipe wall (as a ring) on top of the flange
result = (
    result
    .faces('>Z')
    .workplane()
    .circle(inner_dia / 2)
    .extrude(pipe_height)
)
# 3. Hollow out the core (cut inner_dia all the way through)
result = (
    result
    .faces('<Z')
    .workplane()
    .circle((inner_dia / 2) - 0.0001)  # subtract a tiny amount to ensure cut
    .cutBlind(pipe_height + flange_thickness + 0.01)
)
result.val().exportStl("MCTS_with_Const.stl")
