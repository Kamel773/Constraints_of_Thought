from cadquery import cq

cq = cq
# Create a new CadQuery assembly
assembly = cq.Assembly()

# Define the base level dimensions
base_length = 0.75
base_width = 0.658737
base_height = 0.284211

# Define the second step dimensions
second_length = 0.347368
second_width = 0.658737
second_height = 0.135789

# Create the base level rectangle
base_rect = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)

# Create the second step rectangle
second_rect = (cq.Workplane('XY').rect(second_length, second_width).extrude(second_height)).translate((base_length - second_length) / 2, 0, base_height)

# Combine the two rectangles
pedestal = base_rect.union(second_rect)

# Save the 3D model to an STL file
pedestal.val().exportStl('CoT.stl')