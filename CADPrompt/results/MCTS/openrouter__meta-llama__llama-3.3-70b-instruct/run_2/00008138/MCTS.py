from cadquery import cq

# Create a sketch of two concentric circles
outer_diameter = 0.07812
inner_diameter = 0.046741
height = 0.75

# Step 1: Create a sketch of two concentric circles
result = (cq.Workplane("XY")
           .circle(outer_diameter / 2).circle(inner_diameter / 2)
           # Step 2: Extrude the sketch of the concentric circles to a height of 0.75 units
           .extrude(height)
           # Step 3: Translate the hollow cylinder along the Z-axis by half its height to center it vertically
           .translate((0, 0, -height / 2))
           )

# Step 4: The final hollow cylinder model is complete and can be exported for further use or analysis
result.val().exportStl("MCTS.stl")