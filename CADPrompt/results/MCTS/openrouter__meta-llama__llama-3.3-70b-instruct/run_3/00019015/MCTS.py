from cadquery import cq

# Create a sketch of a circle with a diameter of 1.31858 units to serve as the base of the cylinder.
result = (cq.Workplane("XY")
         .circle(1.31858 / 2).extrude(0.468766)
           )
# Create a sketch of a rectangle with dimensions 1.5 units by 0.1875 units to serve as the base of the rectangular prism.
result = (result
         .workplane(offset=0.468766)
         .rect(1.5, 0.1875).extrude(0.075)
           )
# Save the result to an STL file
result.val().exportStl("MCTS.stl")