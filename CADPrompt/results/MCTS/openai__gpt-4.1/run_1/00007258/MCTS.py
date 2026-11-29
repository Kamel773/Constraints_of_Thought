import cadquery as cq

# Step 1: Create a rectangle sketch on the XY plane, centered at the origin
length = 0.19091
width = 0.01705
height = 0.75

result = (
    cq.Workplane("XY")
      .rect(length, width, centered=True)
      .extrude(height, both=True)  # symmetric extrusion about the XY plane
)

# The prism's center is naturally at the origin due to symmetric extrusion
# Save as STL
result.val().exportStl("MCTS.stl")