from cadquery import cq

def create_prism():
    # Create a rectangular prism
    prism = (cq.Workplane("XY")
               .rect(1.5, 0.52105)
               .extrude(0.15789)
              )

    # Calculate the diameter of the semi-circle
    diameter = 0.5 * 1.5 + 2 * 0.067116
    radius = diameter / 2

    # Cut out a semi-circle shape from the length of the prism
    cutout = (cq.Workplane("XY")
               .moveTo(-0.75, 0)
               .circle(radius)
               .extrude(0.15789, combine=False)
              )

    # Position the cutout at the center of one of the longer faces
    result = prism.cut(cutout.translate((0, 0.260525, 0)))

    return result

result = create_prism()
result.val().exportStl("ToT.stl")