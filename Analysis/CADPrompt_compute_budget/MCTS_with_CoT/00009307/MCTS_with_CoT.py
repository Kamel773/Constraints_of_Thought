import cadquery as cq

# Tabletop dimensions
length = 1.5
width = 0.32143
top_height = 0.064286

# Leg dimensions
leg_length = 0.064286
leg_width = width
leg_height = 0.47129

# Leg positions: each is 1/3 of table length from respective end
left_leg_x = -length/2 + length/3
right_leg_x = length/2 - length/3
leg_y = 0
# Legs are under the tabletop
leg_z = -top_height/2 - leg_height/2

tabletop = cq.Workplane("XY").box(length, width, top_height)

left_leg = (
    cq.Workplane("XY")
    .center(left_leg_x, leg_y)
    .workplane(offset=leg_z)
    .box(leg_length, leg_width, leg_height)
)

right_leg = (
    cq.Workplane("XY")
    .center(right_leg_x, leg_y)
    .workplane(offset=leg_z)
    .box(leg_length, leg_width, leg_height)
)

desk = tabletop.union(left_leg).union(right_leg)
desk.val().exportStl("MCTS_with_CoT.stl")