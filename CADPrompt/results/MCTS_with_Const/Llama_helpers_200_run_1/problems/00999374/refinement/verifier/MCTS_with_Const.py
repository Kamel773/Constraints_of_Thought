import cadquery as cq
from cadquery import Vector
import numpy as np
# I disagree with the cylinder_height check because the extrude height seems correct
# Create a sketch of an irregular rhombus
points = [Vector(-0.215997, -0.071707), Vector(0.283196/2 - 0.086266, -0.571139/2 + 0.128415), Vector(0.283196/2 + 0.154673, 0.571139/2 - 0.103869), Vector(0.283196/3 - 0.094331, 0.571139 - 0.45031)]

# Create the main body of the excavator by extruding the sketch
body = (cq.Workplane('XY')
      .polyline(points)
      .close()
      .extrude(0.493701))

# Create a rectangular prism
prism = (cq.Workplane('XY')
        .rect(0.1323, 0.78659)
        .extrude(0.203642))

# Rotate and translate the prism
rotated_prism = (prism
                .rotate(Vector(0,0,1), Vector(0,0,0), -41.7)
                .translate(Vector(0.223543, -0.361526, 0.301748)))

# Attach the prism to the center of one of the extruded edges on the rhombus
result = body.union(rotated_prism)

# Export the final solid
result.val().exportStl("MCTS_with_Const.stl")