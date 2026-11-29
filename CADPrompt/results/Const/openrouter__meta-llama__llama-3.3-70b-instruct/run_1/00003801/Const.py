from cadquery import cq

def create_cylinder_with_hole():
    # Create a cylindrical object with specified dimensions.
    cylinder = cq.Workplane('XY').circle(0.75).extrude(0.09494)

    # Define the central hole's dimensions and create it.
    hole = cq.Workplane('XY').circle(0.46519).extrude(0.09494)

    # Align the central hole with the cylinder's center along the Z-axis and perform a subtractive Boolean operation to create the hole.
    result = cylinder.cut(hole)

    # Return the resulting solid object
    return result

# Create the object and export it as an STL file
result = create_cylinder_with_hole()
result.val().exportStl("Const.stl")