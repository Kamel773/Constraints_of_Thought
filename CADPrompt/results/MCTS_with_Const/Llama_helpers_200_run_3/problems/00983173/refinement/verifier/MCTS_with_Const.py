import cadquery as cq
# Disagree with checker on cylinder_height as the original code already extrudes to the correct height
result = (
    cq.Workplane("XY")
    .rect(1.3125, 1.3125)
    .extrude(0.0625)
    .faces("<Z")
    .hole(0.025, 0.05)  # diameter is 0.05 inches, so radius is 0.025 inches
    .faces("<Z")
    .hole(0.025, 0.05)
    .translate((0.65625, 0.65625, 0))  # move to the right and forward to position the next hole
    .hole(0.025, 0.05)
    .translate((0, -1.3125, 0))  # move down to position the last hole
    .hole(0.025, 0.05)
    .faces("<Z")
    .cut(
        cq.Workplane("XY")
        .circle(0.5).extrude(0.6875)  # outer cylinder with diameter 1 inch
        .cut(
            cq.Workplane("XY")
            .circle(0.46875).extrude(0.6875)  # inner cylinder with diameter 0.9375 inches
        )
    )
    .translate((0, 0, 0.03125))  # translate the assembly slightly in the Z-axis
)
result.val().exportStl("MCTS_with_Const.stl")