from cadquery import cq

# Step 1: Sketch a circle with the outer diameter of 0.85714 units and another circle with the inner hole diameter of 0.535714 units, concentric to the outer circle.
outer_diameter = 0.85714
inner_diameter = 0.535714
height = 0.75

# Create a new CadQuery object
result = cq.Workplane('XY').circle(outer_diameter/2).extrude(height)

# Step 2 & 3: Extrude the sketch of the outer and inner circles to a height of 0.75 units to create the hollow cylinder shape and subtract the inner cylinder from the outer cylinder to create the hollow interior.
result = (cq.Workplane('XY')
           .circle(outer_diameter/2).extrude(height)
           - cq.Workplane('XY').circle(inner_diameter/2).extrude(height))

# Save the output as an STL file
result.val().exportStl("MCTS.stl")