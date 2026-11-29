import cadquery as cq

door_length = 0.416808
door_width = 0.033235
door_height = 0.75
hinge_length = 0.211685
hinge_width = 0.065736
hinge_height = 0.411987
hinge_pad = 0.0065309

# The box function in cadquery does not support a 'center' keyword argument.
# By default, the box is centered on the Workplane origin.
door = cq.Workplane('XY').box(door_length, door_width, door_height)

hinge_x = (door_length + hinge_length) / 2
hinge_z = -(door_height / 2) + hinge_pad

# The extrude function uses 'both' keyword for centering, not 'center'.
# If center=False, extrusion is only in +ve Z direction from the sketch plane.
hinge = (
    cq.Workplane('YZ')
    .rect(hinge_length, hinge_width)
    .extrude(hinge_height, both=False)
    .translate((hinge_x, 0, hinge_z))
)

result = door.union(hinge)

result.val().exportStl("CoV.stl")