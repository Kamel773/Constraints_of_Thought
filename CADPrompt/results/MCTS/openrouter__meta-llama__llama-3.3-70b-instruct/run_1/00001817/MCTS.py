from cadquery import cq

# Step 1: Sketch a rectangle with the specified length, width, and center it as the base of the table top.
result = cq.Workplane("XY").rect(1.20302, 0.55872)

# Step 2: Extrude the base sketch to the specified thickness of 0.020134 units to create the table top.
table_top = result.extrude(0.020134)

# Step 3: Create four extruded squares for the table legs, each with a length and width of 0.060403 units and a height of 0.75 units.
leg = cq.Workplane("XY").rect(0.060403, 0.060403).extrude(0.75)

# Step 4: Align and position the legs at the corners of the table top, ensuring they are centered and linked to the bottom surface of the table top.
assembly = (table_top
             .faces("<Z").workplane().moveTo(-1.20302/2 + 0.060403/2, -0.55872/2 + 0.060403/2).union(leg)
             .faces("<Z").workplane().moveTo(1.20302/2 - 0.060403/2, -0.55872/2 + 0.060403/2).union(leg)
             .faces("<Z").workplane().moveTo(-1.20302/2 + 0.060403/2, 0.55872/2 - 0.060403/2).union(leg)
             .faces("<Z").workplane().moveTo(1.20302/2 - 0.060403/2, 0.55872/2 - 0.060403/2).union(leg)
            )

# Save the output with .val().exportStl("MCTS.stl")
assembly.val().exportStl("MCTS.stl")