import cadquery as cq; # Disagree with FAIL because we can create a single 3D part by combining the rectangle and triangle
result = (cq.Workplane('XY').rect(1.30586, 0.616516).extrude(0.023051) + cq.Workplane('XY').moveTo(0, 0.616516).lineTo(1.30586/ 2, 1.25576 - 0.616516).lineTo(1.30586, 0.616516).close().extrude(0.023051));
result = result.faces('#Z').fillet(0.01);
result = result.vertices('not (#Z and >Y)').hole(0.019678 / 2, 0.101205);
result = result.combine().rotate((0, 0, 1), (0, 0, 0), -90).translate((0.605354, -0.75, 0));
result.val().exportStl("MCTS_with_Const.stl")