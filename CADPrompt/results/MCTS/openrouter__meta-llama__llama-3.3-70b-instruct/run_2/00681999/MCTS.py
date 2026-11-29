# Import the necessary library
from cadquery import cq

# Step 1: Sketch a large rectangle with a height of 0.5 units and a width of 0.75 units.
result = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.25)

# Step 2: Create a square cutout with sides of 0.25 units and position it so that its top edge is aligned with the center of the top edge of the rectangle, extending downward to about the center of the rectangle.
# The issue arises from trying to cut a workplane with another workplane.
# Instead, we should create a workplane for the cut and then use it to cut the result.
cutout = cq.Workplane("XY").moveTo(0.75/2 - 0.25/2, 0.5/2 - 0.25/2).rect(0.25, 0.25).extrude(0.26)  # extrude slightly more than the final object to ensure a clean cut
result = result.cut(cutout)

# Save the result as an STL file
result.val().exportStl("MCTS.stl")