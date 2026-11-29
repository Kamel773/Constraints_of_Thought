from cadquery import cq

def create_tiered_object():
    # Create the base rectangle
    base_rect = (cq.Workplane('XY')
                      .rect(0.5, 0.75)
                      .extrude(0.15))

    # Create the upper rectangle
    upper_rect = (cq.Workplane('XY')
                      .rect(0.5, 0.35)
                      .extrude(0.15))

    # Position the upper rectangle on top of the base rectangle
    tiered_obj = base_rect.union(upper_rect.translate((0, 0.2, 0.15)))

    # Create a circular hole through the center of the upper rectangle
    hole = (cq.Workplane('XY')
                .circle(0.1)
                .extrude(-0.3))

    # Position the hole at the center of the upper rectangle
    tiered_obj = tiered_obj.cut(hole.translate((0, -0.175, 0.15)))

    # Center the object at the origin
    tiered_obj = tiered_obj.translate((0, -0.375, -0.075))

    return tiered_obj

result = create_tiered_object()
result.val().exportStl("CoT.stl")