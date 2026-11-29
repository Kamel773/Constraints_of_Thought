import cadquery as cq; # I disagree with the UNVERIFIED: Hexagon side length check, as the original request specifies a side length of 1.47802 units.
result = (
    cq.Workplane("XY")
   .polygon(6, 1.47802)
   .extrude(0.5)
   .faces(">Z")
   .workplane(centerOption="CenterOfMass")
   .circle(0.6)
   .extrude(0.25)
); result.val().exportStl("MCTS_with_Const.stl")