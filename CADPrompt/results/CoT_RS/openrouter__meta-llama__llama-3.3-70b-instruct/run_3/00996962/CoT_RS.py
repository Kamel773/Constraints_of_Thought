from cadquery import cq

# Define the length and width of the rectangular plate
length = 1.5
width = 2/3 * length
height = 0.078171

groove_length = 0.085714

groove_start = 0.685714

# Create a new CadQuery assembly
plate = cq.Workplane('XY').rect(length, width).extrude(height)

groove = (cq.Workplane('XY')
            .rect(groove_length, height)
            .translate((groove_start - length/2 - groove_length/2, 0, 0))
            .extrude(-width))

# Subtract the groove from the plate to create the slotted groove
result = plate.cut(groove)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")