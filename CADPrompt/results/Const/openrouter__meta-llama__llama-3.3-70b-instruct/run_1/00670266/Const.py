from cadquery import cq


def create_tag():
    # Step 1: Create a rectangular base plate with specified dimensions.
    length = 1.08869
    width = 0.870954
    rect = cq.Workplane("XY").rect(length, width)
    
    # Step 2: Rounding the top edges of the rectangle with a fillet.
    fillet_radius = 0.217746
    rounded_rect = rect.fillet(fillet_radius)
    
    # Step 3: Extrude the rounded rectangle to a specified height.
    height = 0.108869
    extruded_rect = rounded_rect.extrude(height)
    
    # Step 4: Create a small circular cutout centered below the top edges.
    cutout_diameter = 0.195965
    cutout_offset = 0.228625
    cutout_center_x = cutout_offset
    cutout_center_y = 0.5 * width
    cutout_center_z = height - 0.5 * cutout_diameter
    cutout = cq.Workplane("XY").circle(cutout_diameter / 2).extrude(height)
    
    # Step 5: Position the circular cutout at the specified offset from the left edge.
    result = extruded_rect - cutout.translate((cutout_center_x, cutout_center_y, cutout_center_z))
    return result

tag = create_tag()
print(tag.val().exportStl("Const.stl"))