from cadquery import cq

def create_tiered_object():
    # Create a sketch of the first rectangle with specified dimensions.
    rect1 = cq.Workplane("XY").rect(0.475652, 0.049547).extrude(0.317101)
    
    # Create a sketch of the second rectangle with the same length and a smaller width.
    rect2 = cq.Workplane("XY").rect(0.475652, 0.198188).extrude(0.317101)
    
    # Center the second rectangle at the same position as the first rectangle.
    # Since cadquery doesn't support direct alignment or centering between two objects,
    # we need to calculate the position of the second rectangle manually.
    rect2 = rect2.translate((0, (0.049547 - 0.198188) / 2, 0.317101))
    
    # Combine the two rectangles to form the final tiered object.
    tiered_object = rect1.union(rect2)
    
    return tiered_object

tiered_object = create_tiered_object()
tiered_object.val().exportStl("Const.stl")