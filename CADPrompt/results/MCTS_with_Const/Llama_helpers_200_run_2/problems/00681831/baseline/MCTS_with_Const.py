import cadquery as cq; import math
result = (
    cq.Workplane("XY")
 .circle(0.955953 / 2)
 .extrude(0.295686)
 .faces("<Z")
 .workplane(
        offset=-0.272116,
    )
 .moveTo(0.4779765, 0)
 .lineTo(0.4779765 + 0.163062 / 2, 0.163062 / 2)
 .lineTo(0.4779765 + 0.163062 / 2, (0.955953 - 0.698688))
 .lineTo(0.4779765 - 0.163062 / 2, (0.955953 - 0.698688))
 .lineTo(0.4779765 - 0.163062 / 2, 0.163062 / 2)
 .lineTo(0.4779765, 0)
 .close()
 .cutThruAll(True)
).translate((0, 0.295686 / 2, -0.272116))
result.val().exportStl("MCTS_with_Const.stl")