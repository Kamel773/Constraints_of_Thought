import cadquery as cq; import numpy as np

# Define the points for the 2D profile
points = [
    (0, 0.20312),
    (0.168388, 0.102138),
    (0.168388 + 0.20312 / 2, 0.059507),
    (0.168388 + 0.20312 / 2 + 0.168388, 0.135891),
    (0.168388 + 0.20312 / 2 + 0.168388 + 0.168388 / 2, 0.05773),
    (0.168388 + 0.20312 / 2 + 0.168388 + 0.168388, 0.089704),
    (0.676776, 0)
]

# Create the 2D profile
profile = cq.Workplane('XY').polyline(points).close()

# Extrude the 2D profile to form the 3D object
result = profile.extrude(0.75)

# Translate the 3D object along the x-axis
result = result.translate((-.349931, 0, 0))

# Export the final solid as an STL file
result.val().exportStl("MCTS_with_CoT.stl")