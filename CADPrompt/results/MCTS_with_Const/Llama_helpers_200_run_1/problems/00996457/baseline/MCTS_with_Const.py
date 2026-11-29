import cadquery as cq
result = (
    cq.Workplane("XY")
   .circle(0.489821).translate((0.130154, 0))
   .circle(0.489821).translate((-0.130154, 0))
).union(
    (
        cq.Workplane("XY")
       .circle(0.319623).translate((0.130154, 0))
       .circle(0.319623).translate((-0.130154, 0))
    ).extrude(0.006808)
).extrude(0.006808)
result.val().exportStl("MCTS_with_Const.stl")