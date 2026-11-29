from cadquery import cq

# Create the workbench surface
workbench = (cq.Workplane("XY")
             .rect(1.05974, 0.362338)
             .extrude(0.362338)
              # Hollow out the center
             .faces("<Z")
             .rect(0.954546, 0.261039)
             .cutThruAll())

# Create the legs
leg = (cq.Workplane("XY")
      .rect(0.041039, 0.136796)
      .extrude(0.314632))

# Add legs to the left and right side
workbench = (workbench
            .faces(">Z")
             # Left leg
            .workplane(offset=0.314632)
            .moveTo(-0.5*1.05974 + 0.5*0.041039, 0.5*0.362338 - 0.5*0.136796)
            .union(leg)
             # Right leg
            .workplane(offset=0.314632)
            .moveTo(0.5*1.05974 - 0.5*0.041039, 0.5*0.362338 - 0.5*0.136796)
            .union(leg))

# Calculate the distance between the legs
leg_distance = 1.05974 - 0.041039

# Create the rod connecting the legs
rod = (cq.Workplane("XY")
      .circle(0.054261)
      .extrude(leg_distance))

# Add the rod to the workbench
workbench = (workbench
            .faces("<Z")
             # Position the rod to connect the legs near their bottom ends
            .workplane(offset=0.314632 - 0.1)
            .moveTo(-0.5*leg_distance, 0)
            .union(rod))

# Save the workbench as an STL file
workbench.val().exportStl("ToT.stl")