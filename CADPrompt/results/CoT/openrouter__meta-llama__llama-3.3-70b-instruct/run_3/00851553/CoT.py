from cadquery import cq

def create_workbench():
    # Create the upper part of the workbench
    workbench = (cq.Workplane("XY")
                 .rect(1.05974, 0.362338)
                 .extrude(0.362338)
                 # Make the inside of the rectangle hollow
                 .faces("+Z")
                 .rect(0.954546, 0.261039)
                 .cutThruAll()
                 )

    # Add legs to the left and right side of the workbench
    leg = (cq.Workplane("XY")
           .rect(0.041039, 0.136796)
           .extrude(0.314632)
           )
    workbench = (workbench
                 .faces("-Z")
                 .workplane(centerOption="CenterOfMass")
                 .moveTo(-0.5 * (1.05974 - 0.041039), -0.5 * (0.362338 - 0.136796))
                 .union(leg)
                 .moveTo(0.5 * (1.05974 - 0.041039), -0.5 * (0.362338 - 0.136796))
                 .union(leg)
                 )

    # Add a rod connecting the bottom of the left and right leg
    rod = (cq.Workplane("XY")
           .circle(0.054261)
           .extrude(1.05974 - 0.082078)
           )
    workbench = (workbench
                 .faces("-Z")
                 .workplane(centerOption="CenterOfMass")
                 .moveTo(-0.5 * (1.05974 - 0.082078), -0.5 * (0.362338 - 0.108522))
                 .union(rod)
                 )

    return workbench

workbench = create_workbench()
result = workbench.val().exportStl("CoT.stl")