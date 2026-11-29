import cadquery as cq
# Parameters
inner_dia = 0.70248  # inches
outer_dia = 0.825    # inches
pipe_height = 0.75   # inches
flange_thickness = 0.01125  # inches
# 1. Create the inner pipe (solid cylinder) - later will be hollowed to form the pipe
pipe = (
    cq.Workplane("XY")
    .circle(inner_dia / 2)
    .extrude(pipe_height)
)
# 2. Create the flange as a thin disk, concentric with the pipe, at the base
flange = (
    cq.Workplane("XY")
    .circle(outer_dia / 2)
    .extrude(flange_thickness)
)
# 3. Combine flange and pipe
pipe_with_flange = flange.union(pipe)
# 4. Hollow out the pipe by removing the inner core, leaving the flange solid
pipe_with_flange = (
    pipe_with_flange
    .faces("<Z").workplane(centerOption="CenterOfBoundBox")
    .circle((inner_dia / 2) - 0.001)
    .cutBlind(pipe_height)
)
# Export the final solid
pipe_with_flange.val().exportStl("MCTS_with_CoT.stl")