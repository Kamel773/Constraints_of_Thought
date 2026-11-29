from cadquery import cq

def create_workbench():
    # Create the upper part of the workbench
    workbench = (cq.Workplane("XY")
                 .rect(15974, 0.362338)
                 .extrude(0.362338)
                 )
    # Make the inside of the rectangle hollow
    workbench = (workbench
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
                 .fillet(0.01)
                 )
    workbench = (workbench
                 .faces("-Z")
                 .workplane(centerOption="CenterOfMass")
                 .moveTo(-0.5*1.05974+0.5*0.041039, -0.5*0.362338+ 0.5*0.136796)
                 .union(leg)
                 )
    workbench = (workbench
                 .faces("-Z")
                 .workplane(centerOption="CenterOfMass")
                 .moveTo(0.5*1.05974-0.5*0.041039, -0.5*0.362338+ 0.5*0.136796)
                 .union(leg)
                 )
    # Add a rod connecting the bottom of the left and right leg
    rod = (cq.Workplane("XY")
           .circle(0.054261)
           .extrude(1.05974 - 0.041039)
           )
    workbench = (workbench
                 .faces("-Z")
                 .workplane(centerOption="CenterOfMass")
                 .moveTo(-0.5*1.05974+0.5*0.041039, -0.5*0.362338+ 0.5*0.136796)
                 .moveTo(0, 0.314632 + 0.01)
                 .union(rod)
                 )
    return workbench

# Create the workbench and export it as an STL file
result = create_workbench().val()
result.exportStl("CoT.stl")