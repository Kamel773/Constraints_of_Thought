from cadquery import cq

def create_tiered_rectangle():
    # Create the first rectangle
    rect1 = (cq.Workplane("XY")
               .rect(0.475652, 0.049547)
               .extrude(0.317101))

    # Create the second rectangle
    rect2 = (cq.Workplane("XY")
               .rect(0.475652, 0.198188)
               .extrude(0.317101))

    # Combine the two rectangles
    tiered_rect = rect1.union(rect2.translate((0, 0, 0.317101)))

    return tiered_rect

result = create_tiered_rectangle()
result.val().exportStl("CoT.stl")