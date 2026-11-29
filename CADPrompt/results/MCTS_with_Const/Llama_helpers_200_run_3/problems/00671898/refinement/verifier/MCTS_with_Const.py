import cadquery as cq; import numpy as np
# I disagree with the check: is_valid, cylinder_height
result = (cq.Workplane('XY')
   .polyline([(-0.338388, 0), (0, 0.102138), (-0.676776/3, 0.059507)])
   .polyline([(0, 0.059507), (-0.676776/3, 0.059507), (0, 0.135891), (0.676776/3, 0.05773)])
   .polyline([(0.676776/3, 0.05773), (0, 0.05773), (0.338388, 0)])
   .close()
   .extrude(0.75)
   .translate(((-0.349931, 0, 0)))
)
result.val().exportStl("MCTS_with_Const.stl")