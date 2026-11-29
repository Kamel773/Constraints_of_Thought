# Import the necessary library
from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.333015 units and a width of 0.908225 units
rect = cq.Workplane("XY").rect(0.333015, 0.908225)

# Step 2: Extrude the sketched rectangle to a height of 0.006055 units
main_rect = rect.extrude(0.006055)

# Step 3: Create four small square cutouts at each corner of the rectangle
# Define the cutout size
cutout_size = 0.090822

# Create the cutouts at each corner
cutout1 = cq.Workplane("XY").rect(cutout_size, cutout_size).extrude(0.006055)
cutout2 = cq.Workplane("XY").rect(cutout_size, cutout_size).extrude(0.006055)
cutout3 = cq.Workplane("XY").rect(cutout_size, cutout_size).extrude(0.006055)
cutout4 = cq.Workplane("XY").rect(cutout_size, cutout_size).extrude(0.006055)

# Position the cutouts at each corner
cutout1 = cutout1.translate((0, 0, 0))
cutout2 = cutout2.translate((0.242193, 0, 0))
cutout3 = cutout3.translate((0.242193, 0.817403, 0))
cutout4 = cutout4.translate((0, 0.817403, 0))

# Subtract the cutouts from the main rectangle
result = main_rect - cutout1 - cutout2 - cutout3 - cutout4

# Export the result as an STL file
result.val().exportStl("MCTS.stl")