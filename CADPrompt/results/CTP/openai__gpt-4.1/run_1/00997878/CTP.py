import cadquery as cq

block_length = 0.448905
block_width = 0.75
block_height = 0.136861
hole_length = 0.328467
hole_width = 0.229927
hole_spacing = 0.104015
hole_corner_radius = min(hole_length, hole_width) * 0.1
hole_x_offset = (hole_length + hole_spacing) / 2

# Create block
result = (
    cq.Workplane('XY')
      .rect(block_length, block_width)
      .extrude(block_height)
)

# Cut the holes through all (make filleted rectangles and cut through)
result = (
    result
      .faces('>Z')
      .workplane()
      .pushPoints([(-hole_x_offset, 0), (hole_x_offset, 0)])
      .rect(hole_length, hole_width)
      .edges('|Z')
      .fillet(hole_corner_radius)
      .cutThruAll()
)

result.val().exportStl('CTP.stl')