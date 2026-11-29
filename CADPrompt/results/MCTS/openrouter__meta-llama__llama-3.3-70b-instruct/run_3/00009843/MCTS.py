from cadquery import cq

# Step 1: Create the base part
result = (cq.Workplane("XY")
           .rect(1.40217, 0.062517)
           .extrude(0.75)
           )

# Step 2: Create the second rectangle on top of the first one
result = (result
           .workplane(offset=0.75)
           .rect(1.27174, 0.103421)
           .extrude(0.75)
           )

# Step 3: Create the isosceles trapezoid on top of the second rectangle
result = (result
           .workplane(offset=1.5)
           .moveTo(-0.66848, -0.0517105)
           .lineTo(0.66848, -0.0517105)
           .lineTo(0.59449, 0.0517105)
           .lineTo(-0.59449, 0.0517105)
           .close()
           .extrude(0.75)
           )

# Save the result to an STL file
result.val().exportStl("MCTS.stl")