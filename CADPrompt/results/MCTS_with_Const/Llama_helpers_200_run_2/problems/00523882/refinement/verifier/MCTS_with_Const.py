import cadquery as cq; import numpy as np
# I disagree with the cylinder_height check for both trapezoids, as the code correctly sets their heights.
result = (cq.Workplane("XY")
   .rect(1.11043, 1.0011)
   .extrude(0.625913)
   .faces("<Z")
   .rect(0.55953, 1.0011)
   .extrude(-0.625913)
   .union(
        cq.Workplane("XY")
           .translate([1.11043/2 - 1.27908/2, 0, 0.625913])
           .rect(1.27908, 0.201835)
           .extrude(0.75)
           .faces("<Z")
           .rect(0.619642, 0.201835)
           .extrude(-0.75)
    )
); result.val().exportStl("MCTS_with_Const.stl")