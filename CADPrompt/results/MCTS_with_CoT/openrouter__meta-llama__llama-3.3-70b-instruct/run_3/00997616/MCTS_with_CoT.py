import cadquery as cq; result = (cq.Workplane("XY").
       rect(1.30586, 0.616516).
       polygon(3, 0.5 * 1.30586).
       translate((0, 0.616516)).
       add(cq.Workplane("XY").
           rect(1.30586, 0.616516)).
       cut(cq.Workplane("XY").
           moveTo(-1.30586 / 2 + 0.019678 / 2, -0.616516 / 2).
           line(0.019678, 0).
           line(0, 0.101205).
           line(-0.019678, 0).
           close().
           extrude(0.023051)).
       cut(cq.Workplane("XY").
           moveTo(1.30586 / 2 - 0.019678 / 2, -0.616516 / 2).
           line(-0.019678, 0).
           line(0, 0.101205).
           line(0.019678, 0).
           close().
           extrude(0.023051)).
       extrude(0.023051).
       rotate((0,0,1), (0,0,0), -90).
       translate((0.605354, -0.75, 0));
       result.val().exportStl("MCTS_with_CoT.stl")