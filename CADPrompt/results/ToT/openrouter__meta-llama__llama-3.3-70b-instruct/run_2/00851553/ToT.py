from cadquery import cq

# Create the workbench top
workbench_top = (cq.Workplane("XY").rect(1.05974, 0.362338).extrude(0.362338)
                  .faces("+Z").rect(0.954546, 0.261039).extrude(-0.314632))

# Create the legs
leg = (cq.Workplane("XY").rect(0.041039, 0.136796).extrude(0.314632))

# Position the legs
workbench = (workbench_top
            .faces("-Z").workplane().moveTo(-0.5 * (1.05974 - 0.041039), -0.5 * (0.362338 - 0.136796)).eachpoint(leg)
            .faces("-Z").workplane().moveTo(0.5 * (1.05974 - 0.041039), -0.5 * (0.362338 - 0.136796)).eachpoint(leg))

# Create the rod
rod = (cq.Workplane("XY").circle(0.054261).extrude(1.05974 - 2 * 0.041039))

# Position the rod
workbench_with_rod = (workbench
                      .faces("-Z").workplane().moveTo(-0.5 * (1.05974 - 2 * 0.041039), -0.5 * (0.362338 - 0.136796) - 0.314632).eachpoint(rod))

# Export the result
workbench_with_rod.val().exportStl("ToT.stl")