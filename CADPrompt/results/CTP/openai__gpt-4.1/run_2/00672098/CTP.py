import cadquery as cq

base_length = 0.337772
base_width = 0.75
base_height = 0.021792
side_margin = 0.01816
top_margin = 0.01816
extrude_height = 0.021792
inner_length = base_length - 2 * side_margin
inner_width = base_width - top_margin - side_margin

# Create the outer rectangle and immediately extrude to a solid
base = cq.Workplane('XY').rect(base_length, base_width).extrude(extrude_height)
# Cut the inner rectangle (hole) through the solid
result = base.faces('>Z').workplane().rect(inner_length, inner_width).cutThruAll()

result.val().exportStl('CTP.stl')