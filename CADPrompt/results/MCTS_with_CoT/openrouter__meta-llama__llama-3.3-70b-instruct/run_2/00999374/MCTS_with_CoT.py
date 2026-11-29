import cadquery as cq
from cadquery import Vector

# Create a sketch of an irregular rhombus
irregular_rhombus = (
    cq.Workplane("XY")
   .moveTo(-0.215997, -0.071707)
   .lineTo(0.283196/2 - 0.086266, -0.571139/2 + 0.128415)
   .lineTo(0.283196/2 + 0.154673, 0.571139/2 - 0.103869)
   .lineTo(0.283196/3 - 0.094331, 0.571139 - 0.45031)
   .close()
)

# Extrude the irregular rhombus sketch by a height of 0.493701 to form the main body of the excavator
main_body = irregular_rhombus.extrude(0.493701)

# Create a rectangular prism with dimensions 0.1323 by 0.78659 by 0.203642
rectangular_prism = (
    cq.Workplane("XY")
   .rect(0.1323, 0.78659)
   .extrude(0.203642)
)

# Rotate this prism by -41.7 degrees around the Z-axis and translate it to the position (0.223543, -0.361526, 0.301748)
rotated_prism = (
    rectangular_prism
   .rotateAboutCenter(Vector(0,0,1), -41.7)
   .translate(Vector(0.223543, -0.361526, 0.301748))
)

# Attach this rectangular prism to the center of one of the extruded edges on the rhombus to complete the model
result = main_body.union(rotated_prism)

# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")