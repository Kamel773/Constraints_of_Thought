from cadquery import cq

# Create a sketch of a circle with a radius of 0.014425 units to serve as the base of the cylinder.
result = cq.Workplane("XY").circle(0.014425).extrude(1.5)

# Position the resulting cylinder to be centered at the origin to finalize its placement in the CAD model.
# No additional code is required here as the cylinder is already centered at the origin by default.

# Export the resulting cylinder to an STL file named 'MCTS.stl'
result.val().exportStl("MCTS.stl")