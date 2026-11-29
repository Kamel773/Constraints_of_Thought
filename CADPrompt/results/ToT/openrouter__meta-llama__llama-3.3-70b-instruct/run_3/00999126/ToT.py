from cadquery import cq

def create_3d_object():
    # Create a base rectangle
    base_rect = (cq.Workplane("XY")
                 .rect(1.48234, 0.413495)
                 .extrude(0.039009))

    # Create the right cutout
    right_cutout = (cq.Workplane("XY")
                   .rect(0.147465, 0.183609)
                   .translate((1.48234 - 0.147465 - 0.115044, 0))
                   .extrude(0.039009))

    # Create the left cutout
    left_cutout = (cq.Workplane("XY")
                  .rect(0.320737, 0.187173)
                  .translate((0.101171, 0))
                  .extrude(0.039009))

    # Cut out the rectangles from the base
    result = base_rect.cut(right_cutout).cut(left_cutout)

    # Adjust the object in the X-axis and center it vertically
    result = result.translate((0.008832, 0, 0.039009 / 2))

    return result

result = create_3d_object()
print(result.val().exportStl("ToT.stl"))