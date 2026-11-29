from cadquery import cq


def create_trapezoid():
    # Define the dimensions of the trapezoid
    base_width = 0.767871  # meters
    top_width = 1.04978   # meters
    height = 0.576632     # meters
    length = 0.012814     # meters

    # Sketch the isosceles trapezoid's base shape with the given dimensions
    trapezoid = (cq.Sketch()
              .segment((0, 0), (base_width, 0))
              .segment((base_width, 0), (base_width, height))
              .segment((base_width, height), (top_width, height))
              .segment((top_width, height), (0, height))
              .segment((0, height), (0, 0))
              .finalize())

    # Extrude the sketched base shape to the specified height to create the 3D isosceles trapezoid
    trapezoid_3d = cq.Workplane("XY").placeSketch(trapezoid).extrude(length)

    # Position and align the 3D trapezoid to ensure it is centered, applying the required rotation and translation adjustments for proper orientation in the 3D space
    trapezoid_3d = trapezoid_3d.translate((-(base_width + top_width) / 4, -(height / 2), 0))

    return trapezoid_3d

# Create the 3D trapezoid and export it to an STL file
result = create_trapezoid().val().exportStl("MCTS.stl")