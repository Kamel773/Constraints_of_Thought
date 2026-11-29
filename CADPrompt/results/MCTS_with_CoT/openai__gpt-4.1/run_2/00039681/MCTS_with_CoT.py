import cadquery as cq

# Parameters
height1 = 0.242143
height2 = 0.321568
hole_diam1 = 0.332143
hole_diam2 = 0.728571
outer_diam = 1.0  # Assumed outer diameter, since not specified

# Step 1: Sketch cross-section of first half (smaller hole)
pipe1 = (
    cq.Workplane('XY')
    .circle(outer_diam/2)
    .circle(hole_diam1/2)
    .extrude(height1)
)

# Step 2: Sketch cross-section of second half (larger hole) on top face
pipe2 = (
    pipe1
    .faces('>Z')
    .workplane()
    .circle(outer_diam/2)
    .circle(hole_diam2/2)
    .extrude(height2)
)

# Export the final solid
pipe2.val().exportStl("MCTS_with_CoT.stl")