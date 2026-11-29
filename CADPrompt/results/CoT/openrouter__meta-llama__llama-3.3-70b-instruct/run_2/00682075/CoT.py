from cadquery import cq

# Create a new CadQuery assembly
pedestal = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.25)

# Create the second step
second_step = cq.Workplane("XY").rect(0.75 - 0.25, 0.5).extrude(0.25)

# Create the third step
third_step = cq.Workplane("XY").rect(0.75 -0.25*2, 0.5).extrude(0.25)

# Combine the steps to form the pedestal
pedestal = (cq.Workplane("XY")
            .rect(0.75, 0.5)
            .extrude(0.25)
            .faces("<Z").workplane()
            .rect(0.75 - 0.25, 0.5)
            .extrude(0.25)
            .faces("<Z").workplane()
            .rect(0.75 - 0.25*2, 0.5)
            .extrude(0.25))

# Translate the pedestal to the desired position
pedestal = pedestal.translate((0.375,0.25, -0.020659))

# Save the model as an STL file
pedestal.val().exportStl("CoT.stl")