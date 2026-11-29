from cadquery import cq

def create_block_with_hole_and_slit():
    # Create a rectangular block
    block = (cq.Workplane("XY")
              .rect(0.47368, 0.31579)
              .extrude(0.75))

    # Position a cylinder above the midpoint of the rectangle and negatively extrude it through the block
    cylinder = (cq.Workplane("XY")
                .moveTo(0.47368/2, 0.31579/2)
                .circle(0.196206/2)
                .extrude(-0.75 + 0.146132))

    # Create a thin slit with a width of 0.007895 units
    slit = (cq.Workplane("XY")
            .moveTo(0.47368/2 - 0.007895/2, 0.31579/2)
            .rect(0.007895, 0.196206)
            .extrude(-0.196132))

    # Combine the block, cylinder, and slit into a single solid
    result = block.cut(cylinder).cut(slit)
    return result

result = create_block_with_hole_and_slit()
result.val().exportStl("ToT.stl")