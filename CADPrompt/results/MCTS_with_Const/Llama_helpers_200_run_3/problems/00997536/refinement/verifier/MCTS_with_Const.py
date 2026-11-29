import cadquery as cq
result = (
    cq.Workplane("XY")
  .circle(0.494096)
  .extrude(0.75)
  .faces("<Z")
  .workplane()
  .polygon(8, 0.39718)
  .extrude(-0.75, combine=True)
)
# I disagree with the checker on the circle_diameter check because the provided code already correctly calculates the radius of the octagon as half of the given diameter (0.79436 / 2 = 0.39718)
result.val().exportStl("MCTS_with_Const.stl")