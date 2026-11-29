from cadquery import cq

# Step 1: Sketch a rectangle with outer dimensions 0.06 meters by 0.06 meters and inner dimensions 0.052 meters by 0.052 meters,
# considering the inside padding of 0.0045 meters on all sides.
result = (cq.Workplane("XY")
           .rect(0.06, 0.06)
           .extrude(-0.0045)
           .faces("<Z")
           .rect(0.052, 0.052)
           .extrude(0.75 + 0.0045))

# Step 2: Extrude the sketch to a height of 0.75 meters to form the long rectangular pipe.
# This step is already included in the sketch above.

# Step 3: Position the pipe to be centered at the origin, ensuring it is aligned with the primary axes for potential future assemblies or modifications.
# The pipe is already centered at the origin.

result = result.val().exportStl("MCTS.stl")