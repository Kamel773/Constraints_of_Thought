import cadquery as cq

main_length = 1.05
main_width = 0.375
height = 0.9
groove_length = 0.6
groove_width = 0.15

main = cq.Workplane('XY').rect(main_length, main_width).extrude(height)
left_groove = (
    cq.Workplane('YZ')
    .workplane(offset=-main_length/2)
    .center(0, 0)
    .rect(height, groove_width)
    .extrude(-groove_length)
    .translate((-(main_length/2-groove_length/2), 0, 0))
)
right_groove = (
    cq.Workplane('YZ')
    .workplane(offset=main_length/2)
    .center(0, 0)
    .rect(height, groove_width)
    .extrude(groove_length)
    .translate(((main_length/2-groove_length/2), 0, 0))
)

# The bug was: result is a Compound, which does not have .val().
# Instead, export the Compound directly.
result = cq.Compound.makeCompound([main.val(), left_groove.val(), right_groove.val()])
result.exportStl('CTP.stl')