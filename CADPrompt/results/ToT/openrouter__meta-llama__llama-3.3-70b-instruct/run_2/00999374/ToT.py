# Import necessary libraries
from cadquery import cq

# Create a sketch of an irregular rhombus
points = [(-0.215997, -0.071707), (0.283196/2 - 0.086266, -0.571139/2 + 0.128415), (0.283196/2 + 0.154673, 0.571139/2 - 0.103869), (0.283196/3 - 0.094331, 0.571139 - 0.45031)]

# Create the main body of the excavator by extruding the sketch
main_body = (cq.Workplane("XY")
              .polyline(points)
              .close()
              .extrude(0.493701))

# Create a rectangular prism
prism = (cq.Workplane("XY")
        .rect(0.1323, 0.78659)
        .extrude(0.203642))

# Rotate and translate the prism
rotated_prism = (prism
                .rotate((0, 0, 1), (0, 0, 0), -41.7)
                .translate((0.223543, -0.361526, 0.301748)))

# Attach the prism to the center of one of the extruded edges on the rhombus
excavator = main_body.union(rotated_prism)

# Export the model as an STL file
excavator.val().exportStl("ToT.stl")