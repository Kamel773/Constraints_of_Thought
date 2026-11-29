import cadquery as cq

# Create the main cylinder
result = cq.Workplane("XY").circle(1.5 / 2).extrude(0.381001)

# Cut the hole by starting on the base face, ensuring the cut goes through the entire cylinder
result = result.faces("<Z").workplane().circle(0.060198 / 2).cutThruAll()

result.val().exportStl("MCTS_with_Const.stl")