
from cadquery import cq

# Create a rectangular prism
lego_block = (
    cq.Workplane('XY')
    .rect(1.23418, 0.617188)
    .extrude(0.75)
)

# Create two short cylinders
cylinders = (
    cq.Workplane('XY')
    .circle(0.1902345)
    .extrude(0.140625)
    .translate((0.5 * (1.23418 - 0.380469 - 2 * 0.118359), 0, 0))
    .union(
        cq.Workplane('XY')
        .circle(0.1902345)
        .extrude(0.140625)
        .translate((-0.5 * (1.23418 - 0.380469 - 2 * 0.118359), 0, 0))
    )
)

# Combine the rectangular prism and the cylinders
result = lego_block.union(cylinders)

# Save the result
result.val().exportStl('CoT.stl')
   