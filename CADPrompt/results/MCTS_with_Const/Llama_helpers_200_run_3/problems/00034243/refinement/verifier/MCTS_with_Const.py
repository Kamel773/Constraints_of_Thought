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
result = main_cylinder.cut(holes).rotate((0,0,0), (0,0,1), 45).rotate((0,0,1), (0,1,0), 90).translate((0, 0, 0.05))
result.val().exportStl("MCTS_with_Const.stl")