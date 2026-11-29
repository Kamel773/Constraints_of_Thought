import cadquery as cq

# Dimensions in meters
length = 0.61135
width = 0.36026
height = 0.33843

# Create the centered rectangular prism
result = (
    cq.Workplane("XY")
    .rect(length, width, centered=True)
    .extrude(height/2, both=True)  # Symmetric extrusion about the origin
)

# Export to STL
result.val().exportStl("MCTS.stl")