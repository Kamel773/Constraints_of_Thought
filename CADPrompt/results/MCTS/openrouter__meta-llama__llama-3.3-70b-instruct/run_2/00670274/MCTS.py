from cadquery import cq

def create_rectangular_object():
    # Step 1: Sketch a rectangle with a length of 0.333015 units and a width of 0.908225 units as the base shape.
    rect = cq.Workplane("XY").rect(0.333015, 0.908225)
    
    # Step 2: Extrude the sketched rectangle to a height of 0.006055 units to create the main rectangular object.
    rect = rect.extrude(0.006055)
    
    # Step 3: Create four small square cutouts at each corner of the rectangle, with dimensions of 0.090822 units by 0.090822 units and a depth equal to the height of the rectangle, to subtract from the main rectangular object's volume.
    cutout_size = 0.090822
    cutout_depth = 0.006055
    cutout1 = cq.Workplane("XY").rect(cutout_size, cutout_size).extrude(cutout_depth)
    cutout2 = cutout1.translate((0.333015 - cutout_size, 0, 0))
    cutout3 = cutout1.translate((0, 0.908225 - cutout_size, 0))
    cutout4 = cutout1.translate((0.333015 - cutout_size, 0.908225 - cutout_size, 0))
    rect = rect - cutout1 - cutout2 - cutout3 - cutout4
    
    return rect

result = create_rectangular_object()
result.val().exportStl("MCTS.stl")