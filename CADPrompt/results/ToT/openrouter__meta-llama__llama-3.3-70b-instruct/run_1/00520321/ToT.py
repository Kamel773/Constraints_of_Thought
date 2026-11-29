from cadquery import cq

def create_lego_block():
    # Create a rectangular prism
    block = cq.Workplane("XY").rect(1.23418, 0.617188).extrude(0.75)

    # Calculate the position of the cylinders
    cylinder_diameter = 0.380469
    cylinder_height = 0.140625
    padding = 0.118359
    cylinder_spacing = (1.23418 - 2 * cylinder_diameter) / 2 - padding

    # Create two short cylinders
    cylinder1 = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height)
    cylinder2 = cylinder1.translate((cylinder_spacing, 0, 0))

    # Combine the block and the cylinders
    result = block.union(cylinder1).union(cylinder2)

    return result

# Save the output as an STL file
result = create_lego_block()
result.val().exportStl("ToT.stl")