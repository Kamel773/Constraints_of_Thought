import cadquery as cq
inner_dia = 0.70248
pipe_height = 0.75
flange_outer_dia = 0.825
flange_thickness = 0.01125
pipe_outer_dia = inner_dia  # Outer diameter of the pipe is the same as the inner; if not, change here
pipe_outer_radius = inner_dia / 2
# Create pipe as a hollow cylinder (tube)
pipe = cq.Workplane("XY").circle(inner_dia / 2).circle(inner_dia / 2 - 0.001).extrude(pipe_height)
# Fix: The above creates an empty shell, so we need a solid. Instead, let's make a tube with a small wall (0.001 inch thick)
# If the wall thickness is not specified, set it to a minimal value
# It's better to use an actual pipe outer diameter, but for now we'll use a tiny wall
# If a proper outer diameter is known, use: pipe = cq.Workplane("XY").circle(pipe_outer_dia / 2).circle(inner_dia / 2).extrude(pipe_height)
pipe = cq.Workplane("XY").circle(inner_dia / 2 + 0.01).circle(inner_dia / 2).extrude(pipe_height)
# Create flange at base (Z=0) as a thin ring
flange = (
    cq.Workplane("XY")
    .circle(flange_outer_dia / 2)
    .circle(inner_dia / 2)
    .extrude(flange_thickness)
)
result = flange.union(pipe.translate((0, 0, flange_thickness)))
result.val().exportStl("MCTS_with_Const.stl")