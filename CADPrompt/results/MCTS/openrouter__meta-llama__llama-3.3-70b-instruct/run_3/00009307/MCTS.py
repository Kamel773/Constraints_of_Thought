from cadquery import cq

desk = (cq.Workplane("XY")
           # Sketch the table surface
          .rect(1.5, 0.32143)
           # Extrude the table surface sketch to a height of 0.064286 units
          .extrude(0.064286)
           # Sketch the leg shape
          .workplane(offset=0.064286, centerOption='CenterOfMass')
          .moveTo(0.5 - 0.25 * 1.5, 0.160715)
          .rect(0.064286, 0.32143)
           # Extrude the leg sketch to a height of 0.47129 units
          .extrude(-0.47129)
           # Create the second leg
          .workplane(offset=0.064286, centerOption='CenterOfMass')
          .moveTo(0.5 + 0.25 * 1.5, 0.160715)
          .rect(0.064286, 0.32143)
          .extrude(-0.47129)
           # Combine the table surface and legs
          .combine()
           # Export the desk as an STL file
          .val()
          .exportStl("MCTS.stl")
           )