import cadquery as cq

door_length = 0.416808
door_width = 0.033235
door_height = 0.75

hinge_length = 0.211685
hinge_width = 0.065736
hinge_height = 0.411987

hinge_padding = 0.0065309

# Create the door (XY plane, center at origin)
result = cq.Workplane("XY").rect(door_length, door_width).extrude(door_height)

# Create the hinge (on XY, at origin, then rotate and translate)
hinge = (
    cq.Workplane("XY")
    .rect(hinge_length, hinge_width)
    .extrude(hinge_height)
    .rotate((0,0,0), (0,0,1), 90)
    .translate((0, -door_width/2 + hinge_width/2, hinge_height/2 + hinge_padding))
)

result = result.union(hinge)

result.val().exportStl("MCTS_with_Const.stl")
