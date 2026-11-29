import cadquery as cq

door_length = 0.416808
door_width = 0.033235
door_height = 0.75
hinge_length = 0.211685
hinge_width = 0.065736
hinge_height = 0.411987
padding = 0.0065309

door = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(door_length, door_width)
    .extrude(door_height)
)

hinge_x = -door_length/2
hinge_y = 0
hinge_z = padding + hinge_height/2

hinge = (
    cq.Workplane("YZ")
    .center(0, 0)
    .rect(hinge_width, hinge_height)
    .extrude(hinge_length)
    .translate((hinge_x + hinge_length/2, hinge_y, hinge_z))
)

result = door.union(hinge)

result.val().exportStl("MCTS_with_Const.stl")
