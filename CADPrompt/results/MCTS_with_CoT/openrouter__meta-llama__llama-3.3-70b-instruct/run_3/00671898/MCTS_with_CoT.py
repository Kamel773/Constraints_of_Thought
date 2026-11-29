import cadquery as cq; import numpy as np
# Define the parameters
base_length = 0.676776
peak1 = 0.102138
trough1 = 0.059507
peak2 = 0.135891
trough2 = 0.05773
peak3 = 0.089704
base_width = 0.20312
extrude_length = 0.75
translate_x = -0.349931
# Create the 2D profile of the three connected triangles
profile = (cq.Workplane('XY')
           .moveTo(0, 0)
           .lineTo(base_length / 2 - (base_length / 4), peak1)
           .lineTo(base_length / 2, trough1)
           .lineTo(base_length / 2, peak2)
           .lineTo(base_length / 2 + (base_length / 4), trough2)
           .lineTo(base_length, peak3)
           .lineTo(base_length, 0)
           .lineTo(0, 0)
           .close()
           )
# Extrude the 2D profile to form the 3D object
object = profile.extrude(extrude_length)
# Translate the 3D object along the x-axis
object = object.translate((translate_x, 0, 0))
# Add a flat bottom to the 3D object
def make_mcts():
    return object
result = make_mcts()
result.val().exportStl("MCTS_with_CoT.stl")