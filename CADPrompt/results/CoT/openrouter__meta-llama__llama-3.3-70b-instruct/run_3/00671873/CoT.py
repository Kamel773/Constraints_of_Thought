from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY")

# Define the base level rectangle dimensions
base_length = 75  # in mm
base_width = 65.87437  # in mm
base_height = 28.4211  # in mm

# Define the second step rectangle dimensions
second_step_length = 34.7368  # in mm
second_step_width = 65.87437  # in mm
second_step_height = 13.5789  # in mm

# Create the base level rectangle
base = cq.Workplane("XY").rect(base_length, base_width).extrude(base_height)

# Create the second step rectangle and position it on top of the base
second_step = cq.Workplane("XY").rect(second_step_length, second_step_width).extrude(second_step_height)

# Position the second step on top of the base
second_step = second_step.translate((0, 0, base_height))

# Create the side profile of the pedestal by combining the two rectangles
pedestal_profile = base.union(second_step)

# Extrude the profile to create the 3D model of the two-step pedestal
pedestal = pedestal_profile

# Save the output as an STL file
result = pedestal.val().exportStl("CoT.stl")