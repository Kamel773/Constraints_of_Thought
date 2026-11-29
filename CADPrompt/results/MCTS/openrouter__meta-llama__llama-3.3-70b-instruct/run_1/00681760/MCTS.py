from cadquery import cq

def create_tiered_object():
    # Create a rectangle with dimensions 0.525 units in length, 0.75 units in width, and 0.1125 units in height
    rect = cq.Workplane("XY").rect(0.525, 0.75).extrude(0.1125)

    # Create a sketch of an isosceles trapezium with the longer base equal to the rectangle's length and the shorter base of 0.3 units,
    # and height matching the rectangle's height
    trap = cq.Workplane("XY").moveTo(0, 0.75/2).lineTo(0.525, 0.75/2).lineTo(0.525, 0.75/2 - 0.1125).lineTo(0.3, 0.75/2 - 0.1125).close().extrude(0.1125)

    # Attach the smaller base of the trapezium to one of the longer edges of the rectangle
    combined = rect.union(trap.translate((0, -0.75/2 + 0.1125/2, 0)))

    # Extrude the combined sketch of the rectangle and trapezium by the width of the rectangle to form the 3D object
    result = combined

    # Position the resulting 3D object in the desired orientation and location within the 3D space
    final_result = result.translate((0, 0, 0))

    return final_result

result = create_tiered_object()
result.val().exportStl("MCTS.stl")