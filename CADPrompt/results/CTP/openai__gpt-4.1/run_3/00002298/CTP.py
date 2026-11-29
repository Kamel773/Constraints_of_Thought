import cadquery as cq

prism_length = 0.75
prism_width = 0.28043
prism_height = 0.02045
cut_length = 0.318403
cut_width = 0.157741
cut_center_y = 0.021963

# 'center' is not a valid argument for CQ's box().
# The box will be centered by default about (0,0,0) when using CQ >=2.0.
# For previous versions, use .centered(True,True,True) if available.
# The rect does NOT have a 'center' argument in CadQuery API 2.x, it's always centered by default.

result = (
    cq.Workplane('XY')
    .box(prism_length, prism_width, prism_height)  # box is always centered
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(0, cut_center_y)
    .rect(cut_length, cut_width)  # removed center=True, rect is always centered
    .cutBlind(-prism_height)
    .rotate((0,0,0), (1,0,0), -90)
    .translate((0,0,0))
)

result.val().exportStl('CTP.stl')