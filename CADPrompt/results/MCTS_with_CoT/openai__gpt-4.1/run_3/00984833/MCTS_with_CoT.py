import cadquery as cq

length = 0.475652
base_width = 0.049547
upper_width = 0.198188
height = 0.317101

# Create the base rectangle and extrude
base = cq.Workplane("XY").rect(length, base_width).extrude(height)

# Create the upper, narrower rectangle on top face, centered
upper = base.faces("+Z").workplane().rect(length, upper_width).extrude(height)

result = upper

result.val().exportStl("MCTS_with_CoT.stl")