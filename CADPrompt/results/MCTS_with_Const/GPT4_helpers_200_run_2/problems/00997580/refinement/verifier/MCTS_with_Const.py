import cadquery as cq

# Dimensions for the main body
length = 1.125
width = 1.5
height = 0.06

# Dimensions for the slot
slot_length = 0.3825
slot_width = 0.7575
slot_depth = 0.03

# Create the main rectangular solid
result = cq.Workplane("XY").box(length, width, height)

# Cut the slot, centered on the top face
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox", origin=(0, 0, 0))
    .center(0, 0)
    .rect(slot_length, slot_width, centered=True)
    .cutBlind(-slot_depth)
)

result.val().exportStl("MCTS_with_Const.stl")
