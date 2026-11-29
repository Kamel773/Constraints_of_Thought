from cadquery import cq

# Step 1: Sketch a thin rectangle with a length of 0.75 units and a minimal height of 0.0018 units
rect = cq.Workplane("XY").rect(0.75, 0.0018).extrude(0.001)

# Step 2: Sketch two squares on top of the thin rectangle
square1 = cq.Workplane("XY").moveTo(0.75/2 - 0.021/2, 0.0018).rect(0.021, 0.021).extrude(0.021)
square2 = cq.Workplane("XY").moveTo(0.75/2 - 0.0192/2, 0.0018 + 0.021).rect(0.0192, 0.0192).extrude(0.0192)

# Combine the sketches to form the side profile
profile = rect.union(square1).union(square2)

# Step 3: Extrude is not needed here as we have already extruded our shapes
obj = profile

# Step 4: Refine the model by adding any necessary fillets or chamfers to the extruded object
obj = obj.fillet(0.0001) # decreased the fillet radius to a smaller value to avoid the BRep_API error

# Save the output as an STL file
obj.val().exportStl("MCTS.stl")