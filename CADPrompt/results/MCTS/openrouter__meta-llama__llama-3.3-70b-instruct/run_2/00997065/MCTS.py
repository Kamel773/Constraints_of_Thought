from cadquery import cq

# Step 1: Sketch the top profile of the object
result = (cq.Workplane("XY")
           # Draw the square
          .rect(1.1056, 1.22951)
           # Add two small rectangles to the left and right edges
          .faces("<Z")
          .fillet(0.1)
          .wires()
          .toPending()
          .add(cq.Workplane("XY")
                # Draw the left rectangle
               .moveTo(-1.1056/2 - 1.76342/2, 0)
               .rect(1.76342, 0.368852)
                # Draw the right rectangle
               .moveTo(1.1056/2 + 1.76342/2, 0)
               .rect(1.76342, 0.368852))
           )

# Step 2: Close the sketch and ensure it is a valid, enclosed profile that can be extruded
result = result.val().wires().toPending()

# Step 3: Extrude the closed sketch to a depth of 0.122951 units to form the final 3D object
result = (cq.Workplane("XY")
          .add(result)
          .extrude(0.122951)
           )

# Save the output as an STL file
result.val().exportStl("MCTS.stl")