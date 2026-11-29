import cadquery as cq

block_length = 0.448905
block_width = 0.75
block_height = 0.136861
hole_length = 0.328467
hole_width = 0.229927
hole_separation = 0.104015
hole_fillet_radius = 0.02
hole_center_offset = (hole_width / 2) + (hole_separation / 2)

result = (
    cq.Workplane('XY')
    .rect(block_length, block_width)
    .extrude(block_height)
    .faces('>Z')
    .workplane()
    .pushPoints([(0, hole_center_offset), (0, -hole_center_offset)])
    .rect(hole_length, hole_width)
    .cutThruAll()
)

# Corrected edge selector: no spaces in string syntax selectors.
# '<R' means sharp edges, '|Z' for edges parallel to Z axis.
result = result.edges('|Z&<R').fillet(hole_fillet_radius)

result.val().exportStl('CTP.stl')