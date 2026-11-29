from cadquery import cq

def create_tiered_object():
    # Create the base rectangle
    base_rect = (cq.Workplane("XY")
                 .rect(0.5, 0.75)
                 .extrude(0.15))

    # Create the upper rectangle
    upper_rect = (cq.Workplane("XY")
                  .moveTo(0, 0.75/2 - 0.35/2)
                  .rect(0.5, 0.35)
                  .extrude(0.15))

    # Combine the two rectangles
    tiered_obj = base_rect.union(upper_rect)

    # Create a circular hole through the center of the upper rectangle
    hole = (cq.Workplane("XY")
            .moveTo(0, 0.75/2 - 0.35/2)
            .circle(0.1)
            .extrude(0.3))

    # Subtract the hole from the tiered object
    tiered_obj = tiered_obj.cut(hole)

    # Center the object at the origin
    tiered_obj = tiered_obj.translate((0, 0, -0.15))

    return tiered_obj

result = create_tiered_object()
result.val().exportStl("CoT_RS.stl")