from cadquery import cq

# Define the dimensions
base_length = 0.75
base_width = 0.658737
base_height = 0.284211
step_length = 0.347368
step_width = 0.658737
step_height = 0.135789

# Create a new CadQuery object
pedestal = cq.Workplane("XY").rect(base_length, base_width).extrude(base_height)

# Position the smaller rectangle on top of the larger one, centered along the width and length of the base
step = (cq.Workplane("XY")
         .rect(step_length, step_width)
         .extrude(step_height)
         .translate((base_length / 2 - step_length / 2, base_width / 2 - step_width / 2, base_height)))

# Combine the two steps into a single object
pedestal = pedestal.union(step)

# Export the 3D model as an STL file
pedestal.val().exportStl("MCTS.stl")