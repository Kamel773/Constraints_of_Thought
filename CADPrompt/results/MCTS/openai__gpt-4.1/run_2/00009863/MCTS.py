import cadquery as cq

# Dimensions
length = 1.5        # X direction
width = 0.83721     # Y direction
height = 0.07849    # Z direction

# Build the centered rectangular prism
result = (
    cq.Workplane("XY")
    .center(0, 0)  # Center the rectangle at the origin
    .rect(length, width, centered=True)
    .extrude(height)
)

# Export to STL
result.val().exportStl("MCTS.stl")