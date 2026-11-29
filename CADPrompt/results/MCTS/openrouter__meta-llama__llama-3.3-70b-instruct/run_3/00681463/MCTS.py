from cadquery import cq

# Create a base sketch of a rectangle with the specified dimensions
result = (cq.Workplane("XY")
          .rect(1.5, 0.004152)
          .extrude(0.720946)
          .fillet(0.0001))  # Decreased fillet radius to a smaller value to avoid errors

# Save the result to an STL file
result.val().exportStl("MCTS.stl")