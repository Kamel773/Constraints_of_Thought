import cadquery as cq; result = (cq.Workplane("XY").circle(0.235169).extrude(0.75) # large cylinder
                   .faces("<Z").workplane().moveTo(0.247881, 0).circle(0.076271).extrude(-0.082627) # small cylinder
                   .faces("<Z").workplane().moveTo(0.247881, 0).circle(0.037991).extrude(-0.190678) # smallest cylinder
                   ).rotate(cq.Vector(0, 1, 0), -90); result.val().exportStl("MCTS_with_Const.stl")