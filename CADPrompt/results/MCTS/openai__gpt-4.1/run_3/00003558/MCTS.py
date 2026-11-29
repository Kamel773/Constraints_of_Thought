import cadquery as cq

# Step 1: Sketch a rectangle with the given length and width on the XY plane
length = 0.59437
width = 0.44577
height = 0.37148

# Centered rectangle at origin on XY
workpiece = (
    cq.Workplane("XY")
    .rect(length, width, centered=True)
    .extrude(height)
)

# Step 3: Ensure the base lies on the XY plane (already the case after extrude)
# (Nothing extra needed since extrusion is upwards from XY plane)

# Export the result as STL
workpiece.val().exportStl("MCTS.stl")