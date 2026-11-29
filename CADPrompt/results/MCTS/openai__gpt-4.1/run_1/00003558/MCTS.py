import cadquery as cq

# Step 1: Sketch the rectangle on the XY plane, centered at the origin
length = 0.59437
width = 0.44577
height = 0.37148

# Make rectangle centered at origin, then extrude upward
part = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
    # Step 3: Move so that the base is at Z=0 (align base with origin)
    .translate((0, 0, height/2))
)

# Export to STL
part.val().exportStl("MCTS.stl")