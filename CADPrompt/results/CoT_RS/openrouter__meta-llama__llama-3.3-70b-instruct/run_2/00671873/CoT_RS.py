from cadquery import cq

# Create a new CadQuery part
part = cq.Workplane()

# Define the dimensions of the base level
base_length = 0.75
base_width = 0.658737
base_height =0.284211

# Define the dimensions of the second step
step_length = 0.347368
step_width = 0.658737
step_height =0.135789

# Create the side profile of the pedestal using two rectangles
profile = (cq.Sketch()
             .rect(base_length, base_width)
             .push([base_length / 2 - step_length / 2, 0])
             .rect(step_length, step_width))

# Extrude the profile to create the 3D model of the two-step pedestal
pedestal = (cq.Workplane('XY')
              .placeSketch(profile)
              .extrude(base_height + step_height))

# Save the 3D model as an STL file
pedestal.val().exportStl('CoT_RS.stl')