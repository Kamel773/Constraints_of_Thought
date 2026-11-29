from cadquery import cq

def create_assembly():
    # Create a square with dimensions 1.3125 inches by 1.3125 inches and extrude it to a height of 0.0625 inches
    square = (cq.Workplane("XY")
               .rect(1.3125, 1.3125)
               .extrude(0.0625))

    # Create four tiny circular holes, each with a diameter of 0.05 inches, positioning each one near a corner of the square
    holes = (cq.Workplane("XY")
               .circle(0.025).extrude(0.0625)
               .translate([0.65625 - 0.025, 0.65625 - 0.025, 0])
               .union(cq.Workplane("XY")
                      .circle(0.025).extrude(0.0625)
                      .translate([-0.65625 + 0.025, 0.65625 - 0.025, 0]))
               .union(cq.Workplane("XY")
                      .circle(0.025).extrude(0.0625)
                      .translate([-0.65625 + 0.025, -0.65625 + 0.025, 0]))
               .union(cq.Workplane("XY")
                      .circle(0.025).extrude(0.0625)
                      .translate([0.65625 - 0.025, -0.65625 + 0.025, 0])))

    # Subtract the holes from the square
    square_with_holes = square.cut(holes)

    # Create a hollow cylinder with an outer diameter of 1 inch and an inner diameter of 0.9375 inches, and extrude it to a height of 0.6875 inches
    cylinder = (cq.Workplane("XY")
                .circle(0.5).extrude(0.6875)
                .cut(cq.Workplane("XY")
                     .circle(0.46875).extrude(0.6875)))

    # Position the cylinder so that it intersects the square in the middle and extends through it
    assembly = square_with_holes.union(cylinder)

    # Translate the entire assembly slightly in the Z-axis by approximately 0.03125 inches
    final_assembly = assembly.translate([0, 0, 0.03125])

    return final_assembly

assembly = create_assembly()
result = assembly.val()
result.exportStl("CoT_RS.stl")