# Import the necessary modules
from cadquery import cq

# Define the parameters
radius = 0.2096155  # Diameter / 2
height = 0.75

# Create the first cylinder
cylinder1 = (cq.Workplane('XY')
                .circle(radius)
                .extrude(height)
                .translate((0, 0, height/2)))

# Create the second cylinder
cylinder2 = (cq.Workplane('XY')
                .circle(radius)
                .extrude(height)
                .translate((-0.09259 - 0.082574, -0.022198 - 0.01872, height/2)))

# Combine the cylinders into a single solid
result = cylinder1.union(cylinder2)

# Export the result to an STL file
result.val().exportStl('MCTS.stl')