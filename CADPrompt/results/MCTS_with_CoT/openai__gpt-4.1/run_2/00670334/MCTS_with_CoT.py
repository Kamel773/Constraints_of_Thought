import cadquery as cq
# Step 1: Create a rectangle sketch with a length of 0.75 units and a width of 0.4 units
result = cq.Workplane("XY").rect(0.75, 0.4).extrude(0.2375)
# Step 3: Add a centered circular hole with a diameter of 0.11875 units through the extruded rectangle
result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox").hole(0.11875)
# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")