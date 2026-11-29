from cadquery import cq

# Create a new CadQuery assembly
plate = (cq.Workplane("XY").rect(1.5, 1.37143).extrude(0.078171))

# Sketch a smaller rectangle for the slotted groove
plate = plate.faces("+Z").workplane().rect(0.085714, 0.078171).extrude(-0.078171, combine=False)

# Position the groove at the specified location
plate = plate.faces("+Z").workplane().rect(0.085714, 0.078171).translate((0.685714 - 0.042857, 0)).extrude(-0.078171, combine=False)

# Subtract the groove from the plate to create the slotted groove
plate = plate.faces("+Z").workplane().rect(1.5, 1.37143).extrude(0.078171).cut(plate.faces("+Z").workplane().rect(0.085714, 0.078171).translate((0.685714 - 0.042857, 0)).extrude(-0.078171))

# Save the final 3D object as an STL file
plate.val().exportStl("CoT.stl")