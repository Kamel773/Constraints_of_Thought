import cadquery as cq

# Step 1: Create a circle with a diameter of 1.5 units on the YZ plane
cylinder = (
    cq.Workplane("YZ")
    .circle(1.5 / 2)
    .extrude(0.440903, both=False)
)
# The extrusion is already along the X-axis (normal to YZ), so the cylinder's axis is aligned with X.
# No further orientation is needed.

# Export the result as STL
cylinder.val().exportStl("MCTS.stl")