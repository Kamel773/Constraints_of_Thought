
from cadquery import cq

# Create the workbench top
workbench_top = (
    cq.Workplane('XY')
    .rect(1.05974, 0.362338)
    .extrude(0.362338)
    .faces('>Z')
    .rect(0.954546, 0.261039)
    .cutThruAll()
)

# Create the legs
leg = (
    cq.Workplane('XY')
    .rect(0.041039, 0.136796)
    .extrude(0.314632)
)

# Position the legs
workbench = (
    workbench_top
    .faces('>Z')
    .fillet(0.01)
    .union(
        leg.translate((0.509387 - 0.020519, -0.181169, -0.362338))
    )
    .union(
        leg.translate((-0.509387 + 0.020519, -0.181169, -0.362338))
    )
)

# Create the rod
rod = (
    cq.Workplane('XY')
    .circle(0.054261)
    .extrude(0.978146)
)

# Position the rod
workbench = (
    workbench
    .union(
        rod.translate((0, -0.181169 - 0.136796 / 2 + 0.054261, -0.362338 + 0.314632 - 0.054261))
    )
)

# Export the workbench
workbench.val().exportStl('CoT.stl')
   