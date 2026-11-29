import cadquery as cq
# Step 1: Create rectangle base
length = 0.9
width = 1.5
height = 0.75
result = cq.Workplane("XY").rect(length, width).extrude(height)
# Step 2: Position for hole (offset 0.075 units to the left from center along length)
hole_offset_x = -0.075
hole_offset_y = 0
hole_diameter = 0.45
# Step 3: Add the circular hole
result = result.faces("+Z").workplane().center(hole_offset_x, hole_offset_y).hole(hole_diameter)
result.val().exportStl("MCTS_with_CoT.stl")