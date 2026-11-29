from cadquery import cq

def create_assembly():
    # Create a square with dimensions 1.3125 inches by 1.3125 inches and extrude it to a height of 0.0625 inches
    square = (cq.Workplane("XY")
              .rect(1.3125, 1.3125)
              .extrude(0.0625))

    # Create four tiny circular holes, each with a diameter of 0.05 inches, positioning each one near a corner of the square
    holes = (cq.Workplane("XY")
             .move(0.0625, 0.0625)
             .circle(0.025)
             .extrude(-0.0625)
             .union(cq.Workplane("XY")
                    .move(1.25, 0.0625)
                    .circle(0.025)
                    .extrude(-0.0625))
             .union(cq.Workplane("XY")
                    .move(0.0625, 1.25)
                    .circle(0.025)
                    .extrude(-0.0625))
             .union(cq.Workplane("XY")
                    .move(1.25, 1.25)
                    .circle(0.025)
                    .extrude(-0.0625)))

    # Create a hollow cylinder with an outer diameter of 1 inch and an inner diameter of 0.9375 inches, and extrude it to a height of 0.6875 inches
    cylinder = (cq.Workplane("XY")
                .circle(0.5)
                .extrude(0.6875)
                .union(cq.Workplane("XY")
                       .circle(0.46875)
                       .extrude(-0.6875)))

    # Position the cylinder so that it intersects the square in the middle and extends through it
    assembly = (square.cut(holes)
                .cut(cylinder))

    # Translate the entire assembly slightly in the Z-axis by approximately 0.03125 inches
    assembly = assembly.translate((0, 0, 0.03125))

    return assembly

# Save the output with.val().exportStl("ToT.stl")
result = create_assembly()
result.val().exportStl("ToT.stl")