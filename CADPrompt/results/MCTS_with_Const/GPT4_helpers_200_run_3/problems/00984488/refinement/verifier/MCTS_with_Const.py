import cadquery as cq

square_side = 0.86802
semi_diameter = 0.86802
semi_radius = semi_diameter / 2.0
extrude_height = 0.152284

# Draw square base
sketch = (
    cq.Workplane("XY")
    .moveTo(-square_side/2, -square_side/2)
    .lineTo(square_side/2, -square_side/2)
    .lineTo(square_side/2, square_side/2)
    .lineTo(-square_side/2, square_side/2)
    .close()
    # Draw semi-circle attached to the top of the square
    .moveTo(-semi_radius, square_side/2)
    .threePointArc((0, square_side/2 + semi_radius), (semi_radius, square_side/2))
    .close()
)

result = sketch.extrude(extrude_height)
result.val().exportStl("MCTS_with_Const.stl")
