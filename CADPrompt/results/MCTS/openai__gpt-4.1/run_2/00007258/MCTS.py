import cadquery as cq

# Dimensions
length = 0.19091
width = 0.01705
height = 0.75

# Create a rectangle centered at the origin on the XY plane
result = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(length, width, centered=True)
    .extrude(height, both=True)
)

# Export as STL
result.val().exportStl("MCTS.stl")