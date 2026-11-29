from cadquery import cq

def create_tiered_rectangular_object():
    # Create a sketch of the first rectangle
    rect1 = cq.Workplane("XY").rect(0.475652, 0.049547).extrude(0.317101)
    # Create a sketch of the second rectangle centered at the same position as the original rectangle
    rect2 = cq.Workplane("XY").rect(0.475652, 0.198188).extrude(0.317101)
    # Combine the two rectangles to form the tiered object
    tiered_object = rect1.union(rect2.translate((0, 0, 0.317101)))
    return tiered_object

tiered_object = create_tiered_rectangular_object()
tiered_object.val().exportStl("CoT.stl")