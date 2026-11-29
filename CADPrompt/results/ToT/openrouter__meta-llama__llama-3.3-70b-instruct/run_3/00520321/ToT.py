from cadquery import cq

def create_lego_block():
    # Create a rectangular prism
    length = 1.23418
    width = 0.617188
    height = 0.75
    prism = cq.Workplane("XY").rect(length, width).extrude(height)

    # Calculate the diameter and position of the cylinders
    cylinder_diameter = 0.380469
    cylinder_height = 0.140625
    padding = 0.118359
    cylinder_spacing = (length - 2 * cylinder_diameter) / 2 - padding
    cylinder1 = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height).translate((cylinder_spacing, 0, 0))
    cylinder2 = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height).translate((-cylinder_spacing, 0, 0))

    # Combine the rectangular prism and the cylinders
    lego_block = prism.union(cylinder1).union(cylinder2)
    return lego_block

# Create and export the lego block
lego_block = create_lego_block()
result = lego_block.val().exportStl("ToT.stl")