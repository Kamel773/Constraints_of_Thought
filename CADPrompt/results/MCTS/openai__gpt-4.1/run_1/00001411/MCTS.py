import cadquery as cq

# Parameters
radius = 0.014425
height = 1.5

# Create a cylinder centered on the origin
result = (
    cq.Workplane("XY")
      .circle(radius)
      .extrude(height, both=False)
      .translate((0, 0, height / 2))  # Center cylinder on the origin
)

# Export to STL
result.val().exportStl("MCTS.stl")