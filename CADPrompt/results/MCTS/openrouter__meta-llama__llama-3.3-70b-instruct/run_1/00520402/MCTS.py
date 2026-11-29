from cadquery import cq

# Step 1: Sketch a circle with an outer diameter of 0.078575 units and an inner diameter of 0.058318 units
result = (cq.Workplane("XY")
           .circle(0.078575 / 2).circle(0.058318 / 2)
             # Step 2: Extrude the sketch along the z-axis to a height of 0.75 units
           .extrude(0.75)
             # Step3: Cut a semi-circular shape with a diameter of 0.078654units from the middle of the cylinder
           .faces("<Z").workplane().circle(0.078654 / 2).cutThruAll()
             )

# Save the output as an STL file
result.val().exportStl("MCTS.stl")