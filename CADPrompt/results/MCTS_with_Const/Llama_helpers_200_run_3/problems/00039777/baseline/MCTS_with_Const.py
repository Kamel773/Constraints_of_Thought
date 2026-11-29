import cadquery as cq
result = (
    cq.Workplane('XY')
    .polyline(
        [(0, 0), (0.725228, 0), (0.932436, 0.725228/4 + 0.0155), (1.05676, 0.725228/2),
         (0.932436, 0.725228 - (0.725228/4 + 0.0155)), (0.725228, 0.725228), (0, 0.725228)]
    )
    .close()
    .extrude(0.103604)
)
result.val().exportStl("MCTS_with_Const.stl")