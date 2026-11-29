from cadquery import cq

# Define the dimensions
base_length = 0.75
base_width = 0.5
step_reduction = 0.25
extrude_height = 0.25

# Create the side profile
profile = (cq.Workplane("XY")
             .rect(base_length, base_width)
             .extrude(-step_reduction)
             .faces("<Z")
             .workplane()
             .rect(base_length - step_reduction, base_width)
             .extrude(-step_reduction)
             .faces("<Z")
             .workplane()
             .rect(base_length - step_reduction * 2, base_width)
             .extrude(-extrude_height)
             )

# Create the 3D model
model = profile.val()

# Translate the model to the desired position
model = model.translate((0.375, -0.25, -0.020659))

# Export the model as an STL file
model.exportStl("ToT.stl")