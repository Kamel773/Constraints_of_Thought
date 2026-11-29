import cadquery as cq

def create_model():
    # Create the outer circle
    outer_circle = cq.Workplane("XY").circle(0.75).extrude(0.06)
    # Create the inner circle
    inner_circle = cq.Workplane("XY").circle(0.375).extrude(0.375)
    # Perform the union operation
    combined_shape = outer_circle.union(inner_circle)
    # Create the cutting rectangle
    cutting_rect = cq.Workplane("XY").rect(0.21, 0.45).translate((0.675, 0)).extrude(0.06)
    # Cut the combined shape with the rectangle
    result = combined_shape.cut(cutting_rect)
    return result

result = create_model()
result.val().exportStl("CoV.stl")