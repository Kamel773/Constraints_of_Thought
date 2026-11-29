import cadquery as cq
from cadquery import Workplane
result = (
    Workplane('XY')
  .rect(0.440093, 0.143395)
  .extrude(0.143395)
  .faces('>Z').workplane()
  .rect(0.440093, 0.143395).extrude(0.131228)
  .faces('<Z').workplane(centerOption='CenterOfMass')
  .rect(0.382387, 0.721321).extrude(-0.131228)
  .edges().fillet(0.01)
  .translate((0.440093/2 - 0.030417, 0.143395/2 - 0.030417 + 0.001564, 0.143395/2))
)
result.val().exportStl("MCTS_with_Const.stl")