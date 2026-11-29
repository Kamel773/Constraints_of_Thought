import cadquery as cq
from cadquery import Vector

# Define the dimensions
base_length = 0.676776
peak1 = 0.102138
trough12 = 0.059507
peak2 = 0.135891
trough23 = 0.05773
peak3 = 0.089704
base_width = 0.20312
extrude_length = 0.75
translate_x = -0.349931

# Calculate the x-coordinates of the peaks and troughs
x1 = base_length * (peak1 - trough12) / (2 * peak1 - trough12 - trough23)
x2 = base_length / 2
x3 = base_length - x1

# Create the 2D profile
profile = (cq.Workplane('XY')
           .moveTo(0, 0)
           .lineTo(x1, peak1)
           .lineTo(x2, trough12)
           .lineTo(x2, peak2)
           .lineTo(x3, trough23)
           .lineTo(base_length, peak3)
           .close()
           )

# Extrude the profile to form the 3D object
object3d = profile.extrude(extrude_length)

# Translate the object along the x-axis
result = object3d.translate(Vector(translate_x, 0, 0))

# Export the final solid as an STL file
result.val().exportStl("MCTS_with_CoT.stl")