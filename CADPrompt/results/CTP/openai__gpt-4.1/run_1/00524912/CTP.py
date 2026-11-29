import cadquery as cq
door_length = 0.416808
door_width = 0.033235
door_height = 0.75
hinge_length = 0.211685
hinge_width = 0.065736
hinge_height = 0.411987
hinge_padding = 0.0065309
door = cq.Workplane('XY').rect(door_length, door_width).extrude(door_height)
hinge = cq.Workplane('YZ').rect(hinge_length, hinge_width).extrude(hinge_height).rotate((0, 0, 0), (0, 0, 1), 90).translate((door_length/2, 0, hinge_padding + hinge_length/2))
result = cq.Workplane('XY').add(door).add(hinge)
result.val().exportStl('CTP.stl')