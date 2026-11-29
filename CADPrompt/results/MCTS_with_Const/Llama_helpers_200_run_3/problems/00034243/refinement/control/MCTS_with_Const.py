import cadquery as cq
from math import sin, cos, pi
# Create a cylinder with a diameter of 1.5 units and an extrusion height of 0.1 units as the base solid
main_cylinder = cq.Workplane('XY').circle(0.75).extrude(0.1)
# Calculate offset for holes
offset = 0.75 / 2 - 0.1124 / 2 - 0.041187
# Create four smaller cylindrical holes
holes = (
    cq.Workplane('XY')
   .moveTo(offset, offset)
   .circle(0.1124 / 2)
   .extrude(-0.1)
   .add(
        cq.Workplane('XY')
       .moveTo(-offset, offset)
       .circle(0.1124 / 2)
       .extrude(-0.1)
    )
   .add(
        cq.Workplane('XY')
       .moveTo(offset, -offset)
       .circle(0.1124 / 2)
       .extrude(-0.1)
    )
   .add(
        cq.Workplane('XY')
       .moveTo(-offset, -offset)
       .circle(0.1124 / 2)
       .extrude(-0.1)
    )
)
# Rotate the entire configuration by 45 degrees and then rotate 90 degrees around Y-axis
main_cylinder_rotated = main_cylinder.rotate((0,0,0), (0,0,1), 45).rotate((0,1,0), (1,0,0), 90)
hole1 = cq.Workplane('XY').moveTo(offset, offset).circle(0.1124 / 2).extrude(-0.1).rotate((0,0,0), (0,0,1), 45).rotate((0,1,0), (1,0,0), 90)
hole2 = cq.Workplane('XY').moveTo(-offset, offset).circle(0.1124 / 2).extrude(-0.1).rotate((0,0,0), (0,0,1), 45).rotate((0,1,0), (1,0,0), 90)
hole3 = cq.Workplane('XY').moveTo(offset, -offset).circle(0.1124 / 2).extrude(-0.1).rotate((0,0,0), (0,0,1), 45).rotate((0,1,0), (1,0,0), 90)
hole4 = cq.Workplane('XY').moveTo(-offset, -offset).circle(0.1124 / 2).extrude(-0.1).rotate((0,0,0), (0,0,1), 45).rotate((0,1,0), (1,0,0), 90)
holes_rotated = hole1.add(hole2).add(hole3).add(hole4)
# Center the part in 3D space
center_x = 0
center_y = 0
center_z = 0.05
cylinder_with_holes = main_cylinder_rotated.cut(holes_rotated).translate((center_x, center_y, center_z))
result = cylinder_with_holes
result.val().exportStl("MCTS_with_Const.stl")