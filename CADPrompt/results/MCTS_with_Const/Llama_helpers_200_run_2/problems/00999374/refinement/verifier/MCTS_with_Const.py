import cadquery as cq
from cadquery import Vector
# Define the points of the irregular rhombus
points = [Vector(-0.215997, -0.071707), Vector(0.283196/2 - 0.086266, -0.571139/2 + 0.128415), Vector(0.283196/2 + 0.154673, 0.571139/2 - 0.103869), Vector(0.283196/3 - 0.094331, 0.571139 - 0.45031)]
# Create a sketch of the irregular rhombus and extrude it by a height of 0.493701
def create_excavator_body():
    # Create a workplane and draw the polygon defined by the points
    body = (cq.Workplane("XY")
            .polyline(points)
            .close()
            .extrude(0.493701))
    return body
# Create the main body of the excavator
excavator_body = create_excavator_body()
# Define the dimensions and position of the rectangular prism
prism_dim = [0.1323, 0.78659, 0.203642]
prism_pos = Vector(0.223543, -0.361526, 0.301748)
prism_rot = -41.7
# Create the rectangular prism, rotate and translate it
def create_prism():
    prism = (cq.Workplane("XY")
             .box(prism_dim[0], prism_dim[1], prism_dim[2])
             .rotate(Vector(0, 0, 1), Vector(0, 0, 0), prism_rot)
             .translate(prism_pos))
    return prism
# Create the rectangular prism
prism = create_prism()
# Combine the excavator body and the prism to form the final model
result = excavator_body.union(prism)
# Export the final solid as an STL file
result.val().exportStl("MCTS_with_Const.stl")