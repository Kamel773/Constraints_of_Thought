from cadquery import cq

def create_tag():
    # Create a workplane to define the base of the tag
    tag = cq.Workplane('XY').rect(0.75, 0.75)
    
    # Extrude the rectangle to a height of 0.16071 units
    tag = tag.extrude(0.16071)
    
    # Add a semi-circle at the bottom of the rectangle
    tag = tag.faces('<Z').edges().fillet(0.1)
    
    # Create a circular cutout with a diameter of 0.1875 * 0.75 units
    cutout_diameter = 0.1875 * 0.75
    cutout = cq.Workplane('XY').circle(cutout_diameter/2).extrude(0.16071)
    
    # Position the circular cutout at the center of the semi-circle
    cutout = cutout.translate((0, -0.375, 0))
    
    # Perform a subtraction operation to remove the circular cutout from the extruded U-shape
    result = tag.cut(cutout)
    
    return result

# Save the result as an STL file
result = create_tag()
result.val().exportStl('Const.stl')