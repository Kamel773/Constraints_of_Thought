# Import the necessary libraries
from cadquery import cq

# Create the workbench top
workbench_top = (cq.Workplane("XY")
                    .rect(15974, 0.362338)
                    .extrude(0.362338)
                    .faces("+Z")
                    .rect(0.954546, 0.261039)
                    .cutThruAll())

# Create the legs
leg = (cq.Workplane("XY")
        .rect(0.041039, 0.136796)
        .extrude(0.314632))

# Position the legs at the left and right sides of the workbench
leg_left = leg.translate((0.5 * (1.05974- 0.041039),0.5 * (0.362338- 0.136796),0.314632))
leg_right = leg.translate((0.5 * (1.05974 - 0.041039) -1.05974,0.5 * (0.362338- 0.136796), -0.314632))

# Create the rod connecting the legs
rod = (cq.Workplane("XY")
        .circle(0.054261)
        .extrude(1.05974 - 0.041039 - 0.041039))
rod = rod.translate((0,0.5 * (0.362338+ 0.136796), -0.314632 + 0.108522))

# Combine all the parts into a single object
workbench = workbench_top.union(leg_left).union(leg_right).union(rod)

# Save the output as an STL file
workbench.val().exportStl("CoT_RS.stl")