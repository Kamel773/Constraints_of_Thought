from cadquery import cq

tag = (cq.Workplane("XY")
           # Sketch a filled U-shaped figure
          .rect(10, 10)
          .edges('>X').fillet(0.375)
           # Extrude the U-shaped sketch to a height of 0.16071 units
          .extrude(0.16071)
           # Create a circular cutout at the center of the semi-circle
          .faces('>Z').circle(0.1875 / 2).cutThruAll()
           )

tag.val().exportStl("MCTS.stl")