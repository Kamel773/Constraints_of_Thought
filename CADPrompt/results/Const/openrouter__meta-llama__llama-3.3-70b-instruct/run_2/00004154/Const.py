from cadquery import cq

def create_box():
    # Step 1: Create a 3D box with specified dimensions
    length = 0.70588
    width = 0.40809
    height = 0.22059
    box = cq.Workplane("XY").rect(length, width).extrude(height)
    
    # Step 2: Apply fillet to the vertical edges of the box
    fillet_radius = 0.08
    box = box.fillet(fillet_radius)
    
    # Step 3: Translate the box so its base is centered at the origin
    center_x = 0
    center_y = 0
    center_z = -height/2
    box = box.translate((center_x, center_y, center_z))
    
    return box

# Create and export the box
result = create_box()
result.val().exportStl("Const.stl")