from cadquery import cq

def create_rectangular_object():
    # Define the main rectangle
    rect = cq.Workplane("XY").rect(0.333015, 0.908225).extrude(0.006055)

    # Define the cutout dimensions
    cutout_size = 0.090822
    cutout_depth = 0.006055

    # Create the cutouts at each corner
    cutout1 = cq.Workplane("XY").rect(cutout_size, cutout_size).extrude(cutout_depth).translate((0, 0, 0))
    cutout2 = cq.Workplane("XY").rect(cutout_size, cutout_size).extrude(cutout_depth).translate((0.333015 - cutout_size, 0, 0))
    cutout3 = cq.Workplane("XY").rect(cutout_size, cutout_size).extrude(cutout_depth).translate((0.333015 - cutout_size, 0.908225 - cutout_size, 0))
    cutout4 = cq.Workplane("XY").rect(cutout_size, cutout_size).extrude(cutout_depth).translate((0, 0.908225 - cutout_size, 0))

    # Subtract the cutouts from the main rectangle
    result = rect - cutout1 - cutout2 - cutout3 - cutout4

    return result

result = create_rectangular_object()
print(result.val().exportStl("CoT.stl"))