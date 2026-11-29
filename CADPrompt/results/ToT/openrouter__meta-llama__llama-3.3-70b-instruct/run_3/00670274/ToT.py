from cadquery import cq

def create_rectangular_object():
    # Define the main rectangle
    rect = cq.Workplane("XY").rect(0.333015, 0.908225).extrude(0.006055)
    
    # Define the small square cutouts
    cutout = cq.Workplane("XY").rect(0.090822, 0.090822).extrude(0.006055)
    
    # Position the cutouts at each corner and subtract from the main rectangle
    result = (rect - 
             cutout.translate((0.333015 - 0.090822, 0.908225 - 0.090822, 0)) - 
             cutout.translate((0.090822, 0.908225 - 0.090822, 0)) - 
             cutout.translate((0.090822, 0.090822, 0)) - 
             cutout.translate((0.333015 - 0.090822, 0.090822, 0)))
    
    return result

# Save the output as an STL file
result = create_rectangular_object()
result.val().exportStl("ToT.stl")