from cadquery import cq

def create_slotted_plate():
    # Create a new CadQuery assembly
    plate = (cq.Workplane("XY")
               .rect(1.5, 1.37143)
               .extrude(0.078171))

    # Create a smaller rectangle for the slotted groove
    groove = (cq.Workplane("XY")
                .rect(0.085714, 0.078171)
                .extrude(0.078171)  # Extrude the groove to the same height as the plate
                .translate((0.685714 - 0.5 * 1.5, 0, 0)))

    # Subtractively extrude the smaller rectangle through the larger rectangle
    slotted_plate = plate.cut(groove)

    return slotted_plate

# Create the slotted plate and export it as an STL file
slotted_plate = create_slotted_plate()
result = slotted_plate.val().exportStl("CoT.stl")