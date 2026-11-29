import cadquery as cq

base_length = 0.337772
base_width = 0.75
base_height = 0.021792
side_margin = 0.01816
top_margin = 0.01816
extrude_height = 0.021792

inner_rect_length = base_length - 2 * side_margin
inner_rect_width = base_width - 2 * top_margin

# Create the main base
result = (
    cq.Workplane('XY')
    .rect(base_length, base_width)
    .extrude(extrude_height)
    .faces('>Z')
    .workplane()
    .rect(inner_rect_length, inner_rect_width)
    .cutBlind(-extrude_height)
)

result.val().exportStl('CTP.stl')