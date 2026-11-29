import cadquery as cq; import numpy as np; 
result = (cq.Workplane("XY")
   .moveTo(0, 0.242715)
   .circle(0.242715)
   .moveTo(0.485133 + 0.0786925, 0.242715)
   .circle(0.0786925)
   .moveTo(0, 0.242715)
   .lineTo(0.485133 + 0.0786925, 0.242715)
   .lineTo(0.485133 + 0.0786925, -0.242715)
   .lineTo(0, -0.242715)
   .close()
   .extrude(0.243343)); 
result.val().exportStl("MCTS_with_Const.stl")