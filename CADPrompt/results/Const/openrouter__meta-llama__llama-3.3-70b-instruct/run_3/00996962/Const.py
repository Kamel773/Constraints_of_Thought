from cadquery import cq

# Define the dimensions of the rectangular plate
length = 1.5
width = (2/3) * length
height = 0.078171

groove_length = 0.085714
# Since the groove height spans the entire height of the plate
groove_height = height
groove_start = 0.685714

# Step 1-3: Create the rectangular plate
plate = (cq.Workplane("XY")
          .rect(length, width)
          .extrude(height))

# Step 4-6: Create the slotted groove
# First, create the smaller rectangle for the groove
# The position of the groove is defined by the 'groove_start' variable
# We use the workplane to create the groove at the specified position
# Note: The origin (0,0) is at the center of the plate, so we adjust the position accordingly
plate = (plate
        .faces("<Z")  # Select the front face
        .workplane()  # Create a workplane on the selected face
        .rect(groove_length, groove_height)  # Create the groove rectangle
        .translate((groove_start - length/2, 0))  # Position the groove
        .cutThruAll())  # Subtractively extrude the groove through the plate

# Export the final CAD model as an STL file
plate.val().exportStl("Const.stl")