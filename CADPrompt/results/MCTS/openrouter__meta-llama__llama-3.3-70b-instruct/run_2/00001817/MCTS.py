from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.20302 units by 0.55872 units to create the table top.
result = cq.Workplane("XY").rect(1.20302, 0.55872)

# Step 2: Extrude the sketched rectangle to a height of 0.020134 units to create the table top with the specified thickness.
table_top = result.extrude(0.020134)

# Step 3: Create four extruded squares with dimensions 0.060403 units by 0.060403 units by 0.75 units to form the table legs.
leg1 = cq.Workplane("XY").rect(0.060403, 0.060403).extrude(0.75)
leg2 = cq.Workplane("XY").rect(0.060403, 0.060403).extrude(0.75)
leg3 = cq.Workplane("XY").rect(0.060403, 0.060403).extrude(0.75)
leg4 = cq.Workplane("XY").rect(0.060403, 0.060403).extrude(0.75)

# Position the legs at each corner of the table top
leg1 = leg1.translate((0.5 * (1.20302 - 0.060403), 0.5 * (0.55872 - 0.060403), -0.75))
leg2 = leg2.translate((0.5 * (1.20302 - 0.060403), -0.5 * (0.55872 - 0.060403), -0.75))
leg3 = leg3.translate((-0.5 * (1.20302 - 0.060403), 0.5 * (0.55872 - 0.060403), -0.75))
leg4 = leg4.translate((-0.5 * (1.20302 - 0.060403), -0.5 * (0.55872 - 0.060403), -0.75))

# Combine the table top and legs
result = table_top.union(leg1).union(leg2).union(leg3).union(leg4)

# Save the result as an STL file
result.val().exportStl("MCTS.stl")