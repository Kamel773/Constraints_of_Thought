import cadquery as cq
from cadquery import Workplane
result = (
    Workplane('XY')
 .rect(0.440093, 0.143395)
 .extrude(0.143395)
 .faces('>Z').workplane()
 .rect(0.440093, 0.143395)
 .cutBlind(0.721321)
 .edges().fillet(0.017381)
 .translate((0.440093/2 - 0.030417, 0.143395/2 - 0.030417 + 0.001564, 0.143395/2))
)
result.val().exportStl("MCTS_with_Const.stl")