import cadquery as cq

# Dimensions in inches
pipe_inner_dia = 0.70248
pipe_height = 0.75
flange_outer_dia = 0.825
flange_thickness = 0.01125

# Main pipe body (solid cylinder)
pipe = cq.Workplane("XY").circle(pipe_inner_dia / 2).extrude(pipe_height)

# Flange (thin ring at the base)
flange = (
    cq.Workplane("XY")
    .circle(flange_outer_dia / 2)
    .circle(pipe_inner_dia / 2)
    .extrude(flange_thickness)
)

# Union the pipe and flange to form a single solid
result = flange.union(pipe)

result.val().exportStl("MCTS_with_Const.stl")