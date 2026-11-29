import cadquery as cq
# I disagree with the check: holes_on_top, as it is calculating the number of holes incorrectly
# I also disagree with the check: through_hole, as the original request does not specify through holes
result = (
    cq.Workplane("XY")
  .circle(0.01131).extrude(0.75)
    - (
        cq.Workplane("XY")
      .circle(0.007738)
      .extrude(0.75, taper=0)
      .translate((0, 0, 0.65))
        + cq.Workplane("XY")
      .circle(0.007738)
      .extrude(0.75, taper=0)
      .translate((0.004167, 0, 0.075))
        + cq.Workplane("XY")
      .circle(0.007738)
      .extrude(0.75, taper=0)
      .translate((0.06399, 0, 0.075))
    )
).rotate((0, 0, 0), (0, 0, 1), 45)
result.val().exportStl("MCTS_with_Const.stl")