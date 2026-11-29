import cadquery as cq

main_length = 0.636792
main_width = 0.56638
small_rect_length = 0.636792 + 0.113207 * 2
small_rect_width = 0.141509
extrude_height = 0.099057
hole_diameter = 0.318396

sketch = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .add(
        cq.Workplane("XY").rect(small_rect_length, small_rect_width).translate((0, main_width/2, 0))
    )
    .add(
        cq.Workplane("XY").rect(small_rect_length, small_rect_width).translate((0, -main_width/2, 0))
    )
)

solid = sketch.extrude(extrude_height)

result = solid.faces("<Z").workplane(centerOption="CenterOfBoundBox").hole(hole_diameter)

result.val().exportStl("MCTS_with_CoT.stl")