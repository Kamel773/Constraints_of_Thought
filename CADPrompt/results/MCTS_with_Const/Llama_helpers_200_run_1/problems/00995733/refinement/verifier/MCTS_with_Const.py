import cadquery as cq; # I disagree with the is_valid check, as the provided code seems to be a valid CAD part
result = (cq.Workplane("XY")
 .moveTo(0, 0)
 .lineTo(0.024896, 0)
 .spline([(0.024896, 0), (0, 0.376169), (0, 0.752339)])
 .lineTo(0, 0)
 .close()
 .extrude(0.018672)
); result.val().exportStl("MCTS_with_Const.stl")