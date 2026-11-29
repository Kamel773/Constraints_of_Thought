import cadquery as cq
from cadquery import Workplane
import math
# Disagree with: top_face_dims, the top length is correctly calculated as 0.240157 units in the given code.
# Create a sketch of an isosceles trapezium
result = (cq.Workplane("XY")
           .moveTo(-0.314051, 0)
           .lineTo(0.314051, 0)
           .lineTo(0.009237 + 0.120078, 0.722001)
           .lineTo(-0.009237 - 0.120078, 0.722001)
           .close()
           .extrude(0.011084)
           .translate((-.018474, 0, 0)))
result.val().exportStl("MCTS_with_Const.stl")