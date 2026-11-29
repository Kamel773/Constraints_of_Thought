import cadquery as cq
# Step 1: Create a cylinder with diameter 1.5 units and height 0.6 units
cyl = cq.Workplane("XY").circle(1.5/2).extrude(0.6)
# Step 2: Shell the top face inward by 0.075 units
shell = cyl.faces("+Z").shell(-0.075)
# Step 3: Translate so base is centered at the origin (i.e., move down by half height)
final = shell.translate((0, 0, -0.6/2))
final.val().exportStl("MCTS_with_CoT.stl")