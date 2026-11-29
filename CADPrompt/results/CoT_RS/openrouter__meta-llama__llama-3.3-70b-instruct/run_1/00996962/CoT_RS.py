from cadquery import cq

# Define the length and width of the rectangular plate
length = 1.5
width = 2/3 * length
height = 0.078171

groove_length = 0.085714

groove_start = 0.685714

# Create a new CadQuery assembly
plate = (cq.Workplane("XY")
           .rect(length, width)
           .extrude(height)
           )

# Create the slotted groove
plate = (plate.faces("+Z")
           .workplane()
           .rect(groove_length, height)
           .translate((groove_start - length/2, 0))
           .cutThruAll()
           )

# Save the resulting CAD model as an STL file
plate.val().exportStl("CoT_RS.stl")