from cadquery import cq

cqomatic_script = (
    cq.Workplane('XY')
      # Create a 2D sketch of the L-shaped bracket
     .moveTo(0, 0)
     .line(0.333333, 0)
     .line(0, 0.083333)
     .line(-0.333333, 0)
     .close()
      # Extrude the L-shaped sketch to a length of 0.666667 units to form the 3D bracket
     .extrude(0.666667)
      # Save the output as an STL file
)
cqomatic_script.val().exportStl("MCTS.stl")