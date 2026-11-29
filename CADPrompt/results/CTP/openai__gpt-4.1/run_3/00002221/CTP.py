import cadquery as cq
rect_length = 0.0625
rect_width = 0.75
rect_height = 0.0034
prism1 = cq.Workplane('XY').box(rect_length, rect_width, rect_height)
prism2 = (
    cq.Workplane('XY')
    .box(rect_length, rect_width, rect_height)
    .rotate((0, 0, 0), (1, 0, 0), 90)
    .translate((0, -(rect_width - rect_height) / 2, rect_width / 2))
)
result = prism1.union(prism2)
result.val().exportStl('CTP.stl')