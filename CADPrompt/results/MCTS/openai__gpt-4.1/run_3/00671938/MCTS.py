import cadquery as cq

# Parameters
height = 0.75
diameter = 0.419231
radius = diameter / 2

# Circle centers
center1 = (-0.09259, -0.022198)
center2 = (0.082574, 0.01872)

# Create the sketch with two overlapping circles
sketch = (
    cq.Workplane("XY")
    .moveTo(*center1)
    .circle(radius)
    .moveTo(*center2)
    .circle(radius)
)

# Extrude the sketch to the specified height
result = sketch.extrude(height)

# Export as STL
result.val().exportStl("MCTS.stl")