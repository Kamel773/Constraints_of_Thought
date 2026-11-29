import cadquery as cq
hex_side = 1.50001
hex_height = 0.409382
square_side = 0.867904
square_height = 0.272921
hex_sketch = cq.Workplane('XY').polygon(6, 2 * hex_side * (3 ** 0.5) / 3)
hex_solid = hex_sketch.extrude(hex_height)
square_sketch = (
    cq.Workplane('XY')
    .rect(square_side, square_side)
    .rotate((0, 0, 0), (0, 0, 1), 45)
)
square_solid = square_sketch.workplane(offset=hex_height).extrude(square_height)
result = hex_solid.union(square_solid)
result.val().exportStl("MCTS_with_CoT.stl")