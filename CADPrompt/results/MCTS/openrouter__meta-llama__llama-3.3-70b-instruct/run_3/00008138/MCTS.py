from cadquery import cq

# Create a sketch of two concentric circles representing the outer and inner diameters of the cylinder.
result = (cq.Workplane("XY")
           .circle(0.03906, forConstruction=True)  # Outer circle radius
           .circle(0.02337)  # Inner circle radius
           .extrude(0.75)  # Extrude the sketch to a height of 0.75 units
           .translate((0, 0, -0.375))  # Translate the hollow cylinder along the Z-axis by half its height
           )

# Export the resulting solid as a CAD model using CADQuery.
result.val().exportStl("MCTS.stl")