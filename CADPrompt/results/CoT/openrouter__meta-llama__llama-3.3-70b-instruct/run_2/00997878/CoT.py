from cadquery import cq

def create_cinder_block():
    # Create a new CadQuery assembly
    assembly = cq.Assembly()

    # Sketch a rectangle with a length of 0.448905 units and a width of 0.75 units
    rect = cq.Workplane('XY').rect(0.448905, 0.75)

    # Create two symmetrical rectangular holes within the rectangle
    hole1 = rect.center(-0.152007, 0).rect(0.328467, 0.229927).fillet(0.01)
    hole2 = rect.center(0.152007, 0).rect(0.328467, 0.229927).fillet(0.01)

    # Subtract the holes from the rectangle
    result = rect.cut(hole1).cut(hole2)

    # Extrude the sketch to a depth of 0.136861 units
    cinder_block = result.extrude(0.136861)

    # Return the 3D cinder block-like object
    return cinder_block

# Create the cinder block and export it to an STL file
result = create_cinder_block()
result.val().exportStl("CoT.stl")