import cadquery as cq; import numpy as np

# Define the parameters
height = 0.75
radius = 0.2096165
cylinder1_position = (-0.09259, -0.022198, height/2)
cylinder2_position = (0.082574, 0.01872, height/2)

def create_cylinder(position):
    cylinder = (cq.Workplane("XY")
               .circle(radius).extrude(height)
               .translate((position[0], position[1], position[2])))
    return cylinder

cylinder1 = create_cylinder(cylinder1_position)
cylinder2 = create_cylinder(cylinder2_position)
result = cylinder1.union(cylinder2)
result.val().exportStl("MCTS_with_Const.stl")