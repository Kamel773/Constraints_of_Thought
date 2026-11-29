import cadquery as cq

# Step 1: Create the base square
base = cq.Workplane("XY").box(1.5, 1.5, 0.0255)

# Step 2: Cut a centered rectangle hole through the square
result = base.faces('>Z').workplane().rect(0.12, 0.24).cutThruAll()

# Export the result as STL
result.val().exportStl("CoT.stl")