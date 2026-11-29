from cadquery import cq

# Create a sketch of two concentric circles representing the outer and inner diameters of the cylinder.
result = (cq.Workplane("XY")
           .circle(0.375, forConstruction=False) # Outer diameter of 0.75 units
           .circle(0.15625, forConstruction=False) # Inner diameter of 0.3125 units
           .extrude(1.5) # Extrude the sketch along the horizontal axis to a length of 1.5 units
           )

# Position the hollow cylinder to be oriented horizontally, ensuring its axis is parallel to the x-axis.
result = result.translate((0, 0, -0.75)) # Move the cylinder so its axis is at the origin

# Save the output as an STL file
result.val().exportStl("MCTS.stl")