import cadquery as cq
# Step 1: Sketch rectangle with length 1.09115 and width 1.5 on XY-plane
result = cq.Workplane("XY").rect(1.09115, 1.5).extrude(0.361568)
# Step 2 & 3: On top face, sketch centered circle with diameter 0.427203 and extrude by 0.271176
result = result.faces("+Z").workplane(centerOption="CenterOfBoundBox").circle(0.427203/2).extrude(0.271176)
result.val().exportStl("MCTS_with_CoT.stl")