import cadquery as cq

# Create a rectangle centered at the origin
length = 0.19091
width = 0.01705
height = 0.75

# Start a workplane at the origin, sketch rectangle, then extrude symmetrically
result = (
    cq.Workplane("XY")
    .rect(length, width, centered=True)
    .extrude(height, both=True)
)

# Export to STL
result.val().exportStl("MCTS.stl")