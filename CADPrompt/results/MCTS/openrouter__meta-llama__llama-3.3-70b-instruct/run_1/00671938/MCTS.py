from cadquery import cq

diameter = 0.419231
height = 0.75
radius = diameter / 2

# Create a sketch of two overlapping circles
result = (cq.Workplane("XY")
           .circle(radius).circle(radius, (0.175, 0))
           .extrude(height)
           # Position the first cylinder
           .translate((-0.09259, -0.022198, height/2))
           # Create the second cylinder at the specified position
           .union(cq.Workplane("XY")
                  .circle(radius).circle(radius, (0.175, 0))
                  .extrude(height)
                  .translate((0.082574, 0.01872, height/2)))
           )

# Export the result as an STL file
result.val().exportStl("MCTS.stl")