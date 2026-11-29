import cadquery as cq

# Step 1: Sketch a 0.75 by 0.75 unit square on the X-Y plane
base = cq.Workplane("XY").rect(0.75, 0.75)

# Step 2: Extrude the square upward by 0.25 units along the Z-axis
base = base.extrude(0.25)

# Step 3: On the top face, sketch a 0.15 by 0.15 unit square so its top-right corner aligns with the top-right corner of the extruded face
# Calculate the center position for the small square:
# The large square extends from (-0.375, -0.375) to (0.375, 0.375)
# The small square should have its top-right corner at (0.375, 0.375)
# Its center is thus at (0.375 - 0.15/2, 0.375 - 0.15/2) = (0.3, 0.3)

base = (
    base.faces("+Z")
        .workplane(centerOption="CenterOfMass")
        .transformed(offset=(0.3, 0.3, 0))
        .rect(0.15, 0.15)
        .cutBlind(-0.5)
)

# Export as STL
base.val().exportStl("MCTS.stl")