from cadquery import cq

# Create the workbench surface
workbench = (cq.Workplane("XY")
             .rect(15974, 0.362338)
             .extrude(0.362338)
             .faces("<Z")
             .rect(0.954546, 0.261039)
             .cutThruAll())

# Add legs to the left and right side
leg = (cq.Workplane("XY")
      .rect(0.041039, 0.136796)
      .extrude(0.314632))

workbench = (workbench
            .faces(">Z")
            .fillet(0.01)
            .faces("<Z")
            .workplane(offset=-0.362338)
            .center(0.5 * (1.05974 - 0.041039), 0)
            .workplane(offset=-0.314632)
            .moveTo(0.5 * (1.05974 - 0.041039), 0.5 * (0.362338 - 0.136796))
            .union(leg)
            .faces("<Z")
            .workplane(offset=-0.362338)
            .center(0.5 * (1.05974 - 0.041039), 0)
            .workplane(offset=-0.314632)
            .moveTo(0.5 * (1.05974- 0.041039),-0.5 * (0.362338 - 0.136796))
            .union(leg))

# Add a rod connecting the legs
rod = (cq.Workplane("XY")
      .circle(0.054261)
      .extrude(1.05974 -2* 0.5 * (1.05974 -0.041039)))

workbench = (workbench
            .faces("<Z")
            .workplane(offset=0.314632 + 0.01)
            .center((1.05974 - 0.041039) / 2, 0)
            .moveTo((1.05974 - 0.041039) / 2, 0)
            .union(rod))

# Save the workbench model as an STL file
workbench.val().exportStl("CoT_RS.stl")