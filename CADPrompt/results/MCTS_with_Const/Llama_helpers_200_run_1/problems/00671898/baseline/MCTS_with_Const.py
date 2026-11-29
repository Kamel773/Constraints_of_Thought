import cadquery as cq

# Define the parameters
base_length = 0.676776
peak1 = 0.102138
trough1 = 0.059507
peak2 = 0.135891
trough2 = 0.05773
peak3 = 0.089704
base_width = 0.20312
extrude_height = 0.75
translate_x = -0.349931

# Create the 2D profile
profile = (cq.Workplane("XY")
          .moveTo(0, 0)
          .lineTo(base_length / 2 - (base_length - (peak1 - trough1) * 2) / 2, peak1)
          .lineTo(base_length / 2, trough1)
          .lineTo(base_length / 2 + (base_length - (peak2 - trough2) * 2) / 2, peak2)
          .lineTo(base_length / 2 + (base_length - (peak3 - trough2) * 2) / 2, trough2)
          .lineTo(base_length, peak3)
          .close())

# Extrude the profile and translate
result = (profile
          .extrude(extrude_height)
          .translate((translate_x, 0, 0)))

# Export the result
result.val().exportStl("MCTS_with_Const.stl")