import cadquery as cq
length = 0.75
width = 0.5
height = 0.375
diameter = 0.5357
radius = diameter / 2
# Create the rectangular block
result = cq.Workplane('XY').rect(length, width).extrude(height)
# Create a semi-circular profile on the +Y face (long side)
# The flat edge of the semi-circle should align with the rectangle's Y=+width/2 surface, at Z=0
semi_circle_sketch = (
    cq.Workplane('YZ')
    .workplane(offset=width/2)
    .center(0, radius)
    .moveTo(-radius, 0)
    .threePointArc((0, radius), (radius, 0))
    .lineTo(-radius, 0)
    .close()
)
# Cut the semi-circle negatively into the block. Extrude enough to pass fully through
result = result.cut(
    semi_circle_sketch.extrude(height + 0.01)
)
result.val().exportStl("MCTS_with_Const.stl")
