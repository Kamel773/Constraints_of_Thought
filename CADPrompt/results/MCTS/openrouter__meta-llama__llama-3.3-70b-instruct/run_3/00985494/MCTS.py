from cadquery import cq

def create_trapezoid_prism():
    # Sketch the trapezium base with the specified dimensions, ensuring it is centered.
    trap_base = cq.Workplane("XY").moveTo(-0.247704, 0.116545).lineTo(0.247704, 0.116545).lineTo(0.0743715, -0.116545).lineTo(-0.0743715, -0.116545).close()
    # Extrude the centered trapezium base to a width of 0.744939 units to form the prism.
    trap_prism = trap_base.extrude(0.744939)
    # Position the trapezoid prism to ensure it is aligned with the coordinate system and centered at the origin.
    return trap_prism

t = create_trapezoid_prism()
result = t.val().exportStl("MCTS.stl")