from cadquery import cq

tile = (cq.Workplane("XY")
           # Sketch a rectangle with dimensions 0.043025 units in length and 0.985934 units in width.
         .rect(0.043025, 0.985934)
           # Cut off the top two corners of the rectangle to form an irregular hexagon.
         .vertices()
         .fillet(0.5 * (0.985934 - 0.563939))
           # Ensure the remaining top edge lengths are equal to the height of the box minus 1.19693 units.
         .wires()
         .toPending()
         .offset(-0.5 * (0.043025 - (0.043025 - 1.19693)))
           # Extrude the irregular hexagonal sketch by 1.39258 units to form the 3D tile.
         .extrude(1.39258)
       )

tile.val().exportStl("MCTS.stl")