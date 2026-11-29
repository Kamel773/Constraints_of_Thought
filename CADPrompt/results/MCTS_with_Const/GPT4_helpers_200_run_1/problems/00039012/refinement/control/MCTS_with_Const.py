import cadquery as cq

pipe_inner_dia = 0.70248
pipe_height = 0.75
flange_outer_dia = 0.825
flange_thickness = 0.01125

# Create the flange: a thin ring at the base
flange = (
    cq.Workplane("XY")
    .circle(flange_outer_dia / 2)
    .circle(pipe_inner_dia / 2)
    .extrude(flange_thickness)
)

# Create the pipe: a hollow cylinder
pipe = (
    cq.Workplane("XY")
    .circle(pipe_inner_dia / 2)
    .extrude(pipe_height)
)

# Combine flange and pipe
result = flange.union(pipe.translate((0, 0, flange_thickness)))

result.val().exportStl("MCTS_with_Const.stl")
