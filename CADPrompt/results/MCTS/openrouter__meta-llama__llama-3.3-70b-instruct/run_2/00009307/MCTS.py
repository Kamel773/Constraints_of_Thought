from cadquery import cq

desk = (cq.Workplane("XY")
           .rect(1.5, 0.32143)
           .extrude(0.064286)
           .edges("<Z")
           .fillet(0.01)
       )

leg = (cq.Workplane("XY")
         .rect(0.064286, 0.32143)
         .extrude(0.47129)
         .edges("<Z")
         .fillet(0.01)
     )

# Position one leg on the left side and the other on the right side of the table
leg1 = leg.translate((0.25, 0, 0))
leg2 = leg.translate((1.25, 0, 0))

desk_with_legs = desk.union(leg1).union(leg2)

desk_with_legs.val().exportStl("MCTS.stl")