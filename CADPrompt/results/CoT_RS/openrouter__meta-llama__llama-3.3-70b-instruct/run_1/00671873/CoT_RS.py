from cadquery import cq

# Create a new CadQuery assembly
pedestal = cq.Workplane("XY").rect(0.75, 0.658737).extrude(0.284211)

# Draw a smaller rectangle for the second step
second_step = (cq.Workplane("XY")
                  .rect(0.347368, 0.658737)
                  .extrude(0.135789))

# Position the second step on top of the base level
second_step = second_step.translate((0.201316, 0, 0.284211))

# Combine the base level and the second step
pedestal = pedestal.union(second_step)

# Save the 3D model to an STL file
pedestal.val().exportStl("CoT_RS.stl")